# Render CORS and responsiveness check

2026-10-17T03:35:04.095082+00:00

Origin: https://synora-frontend.onrender.com

API: https://synora-oduz.onrender.com

| Request | HTTP | Access-Control-Allow-Origin | Seconds | Result |
| --- | --- | --- | --- | --- |
| OPTIONS /projects | 200 | https://synora-frontend.onrender.com | 0.8 | PASS |
| GET /projects | 401 | https://synora-frontend.onrender.com | 0.31 | PASS |
| GET /projects | 200 | https://synora-frontend.onrender.com | 3.77 | PASS |
| GET /vexa/meetings/active | 200 | https://synora-frontend.onrender.com | 3.06 | PASS |
| GET /projects/proj_d3908082/intelligence/candidates | 200 | https://synora-frontend.onrender.com | 2.77 | PASS |
| GET /health/ready | 200 | https://synora-frontend.onrender.com | 2.22 | PASS |
| GET /projects/proj_d3908082/intelligence/candidates | 200 | https://synora-frontend.onrender.com | 2.77 | PASS |
| GET /vexa/meetings/active | 200 | https://synora-frontend.onrender.com | 2.98 | PASS |
| GET /projects | 200 | https://synora-frontend.onrender.com | 3.05 | PASS |
| GET /projects/proj_d3908082/intelligence/candidates | 200 | https://synora-frontend.onrender.com | 3.64 | PASS |
| GET /projects/proj_d3908082/intelligence/candidates | 200 | https://synora-frontend.onrender.com | 3.66 | PASS |
| GET /projects | 200 | https://synora-frontend.onrender.com | 3.97 | PASS |
| GET /vexa/meetings/active | 200 | https://synora-frontend.onrender.com | 3.95 | PASS |
| GET /vexa/meetings/active | 200 | https://synora-frontend.onrender.com | 3.97 | PASS |
| GET /projects | 200 | https://synora-frontend.onrender.com | 4.0 | PASS |
| GET /projects | 200 | https://synora-frontend.onrender.com | 4.25 | PASS |
| GET /vexa/meetings/active | 200 | https://synora-frontend.onrender.com | 4.28 | PASS |
| GET /projects/proj_d3908082/intelligence/candidates | 200 | https://synora-frontend.onrender.com | 4.27 | PASS |

Result: PASS. Readiness stayed below five seconds during twelve concurrent authenticated requests.
