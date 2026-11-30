"""Probe the live Render API from the frontend origin, including a request burst."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import os
from pathlib import Path
import time

from dotenv import dotenv_values
import requests

ROOT = Path(__file__).resolve().parents[1]
API = "https://synora-oduz.onrender.com"
ORIGIN = "https://synora-frontend.onrender.com"
AUTH = "https://ep-hidden-star-b30n47zs.neonauth.c-4.ap-southeast-1.aws.neon.tech/neondb/auth"


def main():
    render_key = os.environ.get("RENDER_API_KEY")
    if render_key:
        for attempt in range(30):
            states = []
            for service in ("srv-db85cm5g1s2s7393sd20", "srv-db860bgm7kps73d74ffg"):
                response = requests.get(f"https://api.render.com/v1/services/{service}/deploys?limit=1", headers={"Authorization": "Bearer " + render_key}, timeout=15)
                response.raise_for_status()
                deploy = response.json()[0]["deploy"]
                states.append(deploy["status"])
            print("Render deployment:", ", ".join(states), flush=True)
            if all(state == "live" for state in states):
                break
            if any(state in {"build_failed", "update_failed"} for state in states):
                raise RuntimeError("Render deploy failed")
            time.sleep(10)
        else:
            raise RuntimeError("Render deploy did not complete in time")

    credentials = dotenv_values(ROOT / ".env.sample-admin")
    login = requests.post(AUTH + "/sign-in/email", headers={"Origin": ORIGIN}, json={"email": credentials["SAMPLE_ADMIN_EMAIL"], "password": credentials["SAMPLE_ADMIN_PASSWORD"]}, timeout=30)
    login.raise_for_status()
    token = login.json()["token"]
    rows = []

    def probe(method, path, authenticated=True, expected=200, extra_headers=None):
        headers = {"Origin": ORIGIN, **(extra_headers or {})}
        if authenticated:
            headers["Authorization"] = "Bearer " + token
        start = time.monotonic()
        response = requests.request(method, API + path, headers=headers, timeout=120)
        elapsed = round(time.monotonic() - start, 2)
        cors = response.headers.get("Access-Control-Allow-Origin")
        success = response.status_code == expected and cors == ORIGIN
        row = (method + " " + path, response.status_code, cors or "missing", elapsed, "PASS" if success else "FAIL")
        rows.append(row)
        print(*row, flush=True)
        assert success, row
        return response

    error = None
    try:
        probe("OPTIONS", "/projects", False, extra_headers={"Access-Control-Request-Method": "GET", "Access-Control-Request-Headers": "authorization,content-type"})
        probe("GET", "/projects", False, expected=401)
        projects = probe("GET", "/projects").json()
        probe("GET", "/vexa/meetings/active")
        candidate_path = f"/projects/{projects[0]['id']}/intelligence/candidates"
        probe("GET", candidate_path)
        paths = ["/projects", "/vexa/meetings/active", candidate_path] * 4
        with ThreadPoolExecutor(max_workers=12) as pool:
            pending = [pool.submit(probe, "GET", path) for path in paths]
            time.sleep(0.3)
            heartbeat_start = time.monotonic()
            probe("GET", "/health/ready", False)
            assert time.monotonic() - heartbeat_start < 5, "Health probe exceeded Render's five second deadline"
            for future in pending:
                future.result()
        print("PASS: authenticated request burst and readiness probe", flush=True)
    except Exception as exc:
        error = str(exc)
        raise
    finally:
        lines = ["# Render CORS and responsiveness check", "", datetime.now(timezone.utc).isoformat(), "", "Origin: " + ORIGIN, "", "API: " + API, "", "| Request | HTTP | Access-Control-Allow-Origin | Seconds | Result |", "| --- | --- | --- | --- | --- |"]
        lines += ["| " + " | ".join(map(str, row)) + " |" for row in rows]
        lines += ["", "Result: " + ("FAIL: " + error if error else "PASS. Readiness stayed below five seconds during twelve concurrent authenticated requests."), ""]
        (ROOT / "RENDER_CORS_FIX_REPORT.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
