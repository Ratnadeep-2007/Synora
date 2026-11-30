# Synora Final Test Report

Date: 2026-10-15 (updated after deployment)
Scope: service pings, complete pipeline test (3 speakers, 2 known projects,
2 unknown projects), unknown-context filing, canvas output.

## 1. Service pings

| Service | Endpoint | Result |
|---|---|---|
| Frontend (local) | http://localhost:3002 | 200 OK |
| Backend (local) | http://localhost:8000/health | Responded (degraded connectors: Google/WhatsApp not configured locally); required one restart during testing after a hung process |
| Vexa gateway (local) | http://localhost:18056/health | OK (`{"status":"ok","service":"gateway"}`) |
| Neon database (via backend) | `GET /api/v1/projects` | OK, 7 projects at test start |
| Backend (Render) | https://synora-oduz.onrender.com/health/ready | 200 `{"status":"ready"}` (after deployment) |
| Frontend (Render) | https://synora-frontend.onrender.com | 200 (after deployment) |
| Unknown Context (local) | `GET /api/v1/unknown-context/summary` | OK; pending grew 23 -> 68 during the session from live WhatsApp groups (Baileys connected), confirming live ingestion |

Known weakness confirmed live: the single-worker API can time out on
queries while the synchronous pipeline/loops are busy (queued plan item:
move pipeline processing to a background job).

## 2. Pipeline test — meeting `mtg_final_test`

Fixture: "Final Test - PaaniMeter CafeFlow TiffinRoute SoilSaathi"
3 speakers (SPEAKER_00/01/02), 8 utterances, Roman Hinglish, fed through
`VexaSarvamService._persist_transcript` -> `PipelineCoordinator`.

- KNOWN projects: PaaniMeter (existing project `paanimeter`,
  proj_b871745f), CafeFlow (proj_c2c6bc47).
- UNKNOWN projects: TiffinRoute, SoilSaathi (do not exist; must not be
  invented as projects, must land in Unknown Context).

### Routing outcome

| Utterances | Expected | Actual |
|---|---|---|
| PaaniMeter x2 | resolve to `paanimeter` | 0/2 — both went to Unknown Context (MISS) |
| CafeFlow x2 | resolve to CafeFlow | 1/2 (QR-order-tracking utterance routed; kitchen-ticket utterance did not) |
| TiffinRoute x2 | unknown | 2/2 unknown (correct) |
| SoilSaathi x2 | unknown | 2/2 unknown (correct) |

- `resolved_projects: [proj_c2c6bc47]`, `entries_count: 8`,
  `pipeline_processed: true`. No phantom projects were created for
  TiffinRoute/SoilSaathi.
- Known-project routing score: 1/4 correct. PaaniMeter failed despite an
  exact project-name mention — the strongest remaining routing bug found
  by this test (likely deterministic name matching not firing and the
  semantic layer degraded by Groq 429 rate limits observed in logs).

### Unknown Context (GAP 1 fix — verified)

- 7 of 8 evidence rows filed as `UnknownContextItem`s for this meeting
  (all unresolved rows; the one routed CafeFlow row correctly excluded).
- IDs: unk_51067b5c6934, unk_64bac3ea61a0, unk_3996efea7366,
  unk_4508a3fbd9af, unk_14ad5550b74a, unk_99e6d110c87f, unk_b228279e9159.
- Atlas Unknown column contains the TiffinRoute/SoilSaathi content
  (4 texts verified); items render as free notes.

### Knowledge extraction

- Candidates for the meeting: 1 (`action_item` under CafeFlow: "Review QR
  code order tracking change for CafeFlow tomorrow"). Extraction only runs
  for resolved projects by design; unknown-project extraction depends on
  human assignment (GAP 2, still open).

### Meeting canvas (verified)

Artifact `meeting_canvas:mtg_final_test` v2, `ai_status: ai`. Contains
grouped concept sections PAANIMETER / CAFEFLOW / TIFFINROUTE /
SOILSAATHI with stated features and relationship labels (leads to /
enables) — e.g., "PaaniMeter tank level sensor calibration fixed",
"SoilSaathi fertilizer recommendation based on soil report". All 8
utterances are represented.

## 3. Deployment status (completed after the test)

- Release pushed to GitHub `main` (current: session-handling fix
  `f1ce8c1` on top of the Docker build fix `8c179c7`).
- Render (free tier, Singapore): backend
  https://synora-oduz.onrender.com (ready 200), frontend
  https://synora-frontend.onrender.com (200, runtime config points at
  the real backend). Neon Auth enforced (401 without token, no
  X-User-ID bypass). Background workers intentionally not deployed
  (no free plan); WhatsApp batching and the 30s visual-sync loop do
  not run in this deployment.
- Frontend auth sessions are now cached/single-flight with a single
  401-retry (`f1ce8c1`).

## 4. Open findings (ranked)

1. **Known-project routing miss** (this test): exact-name mentions
   (PaaniMeter, one CafeFlow utterance) failed to resolve. Investigate
   deterministic project-name signals and semantic behavior under
   provider rate limiting. Target: 4/4 on retest.
2. **GAP 2**: assigning an unknown item re-files evidence but does not
   run extraction/visual sync, so project memory and canvas do not
   adapt after triage.
3. **`/unknown-context/clusters` returns 500** ('UnknownCluster' object
   has no attribute 'item_count').
4. **Synchronous pipeline freezes the single-worker API** under load;
   move processing to background jobs (Phase 5).
5. Confidence calibration: Phase 0 baseline ECE 0.189 vs target <= 0.08.

## 5. Test-suite status at report time

- Backend: 481 passed (`pytest backend/tests -q`).
- Frontend: `npx tsc --noEmit` clean.
- Phase 0 routing eval (stubbed semantics): precision 1.0, recall 1.0,
  abstention 1.0, wrong-route 0.0, ECE 0.189.
- Memory provider gate: native recall@k 1.0, scope violations 0,
  traceability 1.0; Mem0 adapter unavailable without API key (gate
  correctly stays native).
