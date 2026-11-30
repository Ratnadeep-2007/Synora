# Synora Final Pipeline Test Report

- **Run time (UTC):** 2026-10-15T04:06:01+00:00
- **Test mode:** isolated local SQLite (`backend/final_pipeline_test_run.db`), deterministic LLM, external provider keys disabled
- **Meeting:** `mtg_22fb0fb2c6c1` — 3 generic speakers, 48 utterances
- **Projects:** 2 initialized; 22 topic names intentionally left uninitialized
- **Data safety:** no Neon database, production deployment, or live LLM/STT quota was used

## Service checks

| Service | Result | Details |
|---|---:|---|
| Backend readiness | PASS | HTTP 200; `{'status': 'ready'}` |
| Backend health | PASS | HTTP 200; overall `degraded`; SQLite healthy |
| Frontend | PASS | HTTP 200 on port 3002 |
| WhatsApp status endpoint | PASS | HTTP 200; `{'provider': 'whatsapp', 'status': 'degraded', 'latency_ms': None, 'details': {'client': 'Baileys (@whiskeysockets/baileys)', 'protocol': 'WhatsApp Web Multi-Device WebSocket', 'session_id': 'unconfigured', 'session_status': 'unconfigured', 'active_groups_count': None, 'connected_at': None, 'last_seen': None}}` |
| Vexa application endpoint | PASS | HTTP 200; `{'ok': True, 'active': []}` |
| Vexa service | connected | TCP port 18056; `/v1/models` result: HTTP 404 |
| Memory provider | PASS | HTTP 200; `{'active': 'synora', 'requested': 'synora', 'synora': {'provider': 'synora', 'available': True, 'reason': 'canonical Synora DB retrieval'}, 'mem0': {'provider': 'mem0', 'available': False, 'reason': 'MEM0_API_KEY is not configured'}}` |
| Connector catalog | PASS | HTTP 200; `[{'provider': 'google_meet', 'status': 'degraded', 'latency_ms': 0.0, 'error': 'Google OAuth credentials are not fully configured in environment.', 'details': {'configured': False, 'redirect_uri': 'http://localhost:8000/auth/google/callback'}}, {'provider': 'slack', 'status': 'authentication_required', 'latency_ms': 0.0, 'error': None, 'details': {'api': 'https://slack.com/api', 'supports_webhooks': True, 'configured': False, 'webhook_configured': False}}, {'provider': 'whatsapp', 'status': 'degraded', 'latency_ms': None, 'error': None, 'details': {'client': 'Baileys (@whiskeysockets/baileys)', 'protocol': 'WhatsApp Web Multi-Device WebSocket', 'session_id': 'unconfigured', 'session_status': 'unconfigured', 'active_groups_count': None, 'connected_at': None, 'last_seen': None}}]` |
| Connector: google_meet | degraded | Google OAuth credentials are not fully configured in environment. |
| Connector: slack | authentication_required | No error reported |
| Connector: whatsapp | degraded | No error reported |
| WhatsApp bridge/session | Not connected | Backend status above is authoritative; no live WhatsApp session was exercised |

## Meeting pipeline

| Stage | Result | Details |
|---|---:|---|
| Create known projects | PASS | `proj_1dc76ebb` and `proj_297849be` |
| Ingest meeting | PASS | 48 transcript entries; 3 participants |
| First process | PASS | Evidence and unresolved context filed before routing |
| Route against the two allowed projects | PASS | 4 explicitly tagged known-project utterances routed; 44 unrelated/ambiguous utterances left unresolved; dry-run preview had 48 decisions |
| Reprocess after routing | PASS | Candidate/state/visual pipeline rerun after evidence assignment |
| Evidence distribution | INFO | `{"proj_1dc76ebb": 2, "proj_297849be": 2, "proj_unknown_context": 44}` |
| Candidate statuses | INFO | `{"proposed": 2}` |
| Approved state versions | INFO | `{"proj_1dc76ebb": 1, "proj_297849be": 1}` |
| Canvas element counts | INFO | `{"proj_1dc76ebb": 8, "proj_297849be": 8}` |
| Unknown Context items linked to meeting evidence | INFO | 48 total; 44 pending; 4 resolved to a project |
| Uninitialized project names created | PASS | 0 of 22 exist as projects |

## Acceptance checks

- [x] `health_readiness`
- [x] `backend_health_endpoint`
- [x] `frontend_http`
- [x] `whatsapp_status_endpoint`
- [x] `vexa_app_endpoint`
- [x] `native_memory_provider_health`
- [x] `connector_catalog_endpoint`
- [x] `meeting_created`
- [x] `three_speakers`
- [x] `all_transcript_entries`
- [x] `evidence_created_per_entry`
- [x] `two_known_projects_routed`
- [x] `unknown_topic_evidence_unresolved`
- [x] `unknown_inbox_matches_route_decisions`
- [x] `unknown_project_names_not_created`
- [x] `known_project_state_created`
- [x] `candidate_claims_extracted`
- [x] `visual_artifacts_created`

## Interpretation and limitations

This is an HTTP end-to-end run against an isolated local backend and its SQLite database. It tests transcript ingestion, evidence creation, routing preview and application, post-route processing, state extraction, and canvas persistence. It does not establish Render/Neon behavior or live Google Meet, Slack, WhatsApp, Vexa bot admission, LLM, or transcription connectivity.

**Overall result:** PASS (18/18 acceptance checks passed).
