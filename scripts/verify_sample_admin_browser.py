"""Check live sign-in, reload restoration, rendered Atlas, and sign-out."""
from pathlib import Path
import json
from urllib.parse import urlsplit

from dotenv import dotenv_values
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    credentials = dotenv_values(ROOT / ".env.sample-admin")
    artifacts = ROOT / "artifacts"
    artifacts.mkdir(exist_ok=True)
    checks = []
    failures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, channel="msedge")
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        page.on("requestfailed", lambda r: failures.append({"path": urlsplit(r.url).path, "error": r.failure}))
        try:
            page.goto(credentials["SAMPLE_FRONTEND_URL"], wait_until="domcontentloaded", timeout=120000)
            page.get_by_label("Email", exact=True).fill(credentials["SAMPLE_ADMIN_EMAIL"])
            page.get_by_label("Password", exact=True).fill(credentials["SAMPLE_ADMIN_PASSWORD"])
            page.get_by_role("button", name="Sign in", exact=True).click()
            page.get_by_text("Good to have you back.", exact=True).wait_for(timeout=90000)
            checks.append("Sign-in opens the Synora workspace")
            page.reload(wait_until="domcontentloaded")
            page.get_by_text("Good to have you back.", exact=True).wait_for(timeout=90000)
            checks.append("Session restored after reload")
            page.get_by_role("button", name="View living atlas", exact=True).click()
            page.get_by_role("heading", name="Project Atlas").wait_for(timeout=60000)
            page.locator(".excalidraw").first.wait_for(timeout=90000)
            page.wait_for_timeout(3000)
            page.screenshot(path=str(artifacts / "sample-admin-atlas.png"), full_page=True)
            checks.append("Atlas loads the Excalidraw UI")
            page.get_by_role("button", name="Settings", exact=True).click()
            page.get_by_role("button", name="Sign out", exact=True).wait_for(timeout=30000)
            expect(page.get_by_label("Workspace name", exact=True)).to_have_value("Synora Demo Workspace", timeout=30000)
            checks.append("Cloud workspace name is displayed")
            page.get_by_role("button", name="Sign out", exact=True).click()
            page.get_by_role("heading", name="Sign in", exact=True).wait_for(timeout=60000)
            checks.append("Sign-out returns to sign-in")
        except Exception as exc:
            checks.append("FAIL: " + str(exc))
            page.screenshot(path=str(artifacts / "sample-admin-browser-failure.png"), full_page=True)
            raise
        finally:
            (artifacts / "sample-admin-browser-results.json").write_text(json.dumps({"checks": checks, "failed_requests": failures}, indent=2), encoding="utf-8")
            for check in checks:
                print(check, flush=True)
            browser.close()


if __name__ == "__main__":
    main()
