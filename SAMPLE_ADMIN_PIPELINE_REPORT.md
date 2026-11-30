# Sample admin live pipeline report

Time: 2026-10-15T06:44:32.925212+00:00

Frontend: https://synora-frontend.onrender.com

Backend: https://synora-oduz.onrender.com

Sample credentials: local ignored `.env.sample-admin` (excluded from this report).

| Request | HTTP status | Seconds |
| --- | --- | --- |
| GET /auth/workspace-access | 200 | 4.22 |
| GET /auth/me | 200 | 2.56 |
| GET /health/ready | 200 | 0.81 |
| GET /connectors | 200 | 2.23 |
| GET /projects | 200 | 3.09 |
| GET /meetings | 200 | 2.76 |
| POST /projects/proj_154a8ec4/meetings/mtg_2fddb4dadd7e/process | 200 | 62.27 |
| GET /meetings/mtg_2fddb4dadd7e | 200 | 3.8 |
| GET /projects/proj_154a8ec4/meetings/mtg_2fddb4dadd7e/intelligence | 200 | 2.95 |
| GET /projects/proj_154a8ec4/knowledge | 200 | 2.75 |
| GET /projects/proj_154a8ec4/state/proposals | 200 | 3.48 |
| GET /projects/proj_154a8ec4/state | 200 | 2.77 |
| POST /projects/proj_154a8ec4/state/proposals/chg_6a72f439a3bc/approve | 200 | 5.94 |
| GET /projects/proj_154a8ec4/state | 200 | 2.8 |
| Stale proposal remains pending for re-evaluation | EXPECTED_REVIEW | - |
| GET /projects/proj_154a8ec4/state | 200 | 2.74 |
| Stale proposal remains pending for re-evaluation | EXPECTED_REVIEW | - |
| GET /projects/proj_154a8ec4/state | 200 | 2.78 |
| Stale proposal remains pending for re-evaluation | EXPECTED_REVIEW | - |
| GET /projects/proj_154a8ec4/state | 200 | 2.77 |
| Stale proposal remains pending for re-evaluation | EXPECTED_REVIEW | - |
| GET /projects/proj_154a8ec4/state | 200 | 3.47 |
| Stale proposal remains pending for re-evaluation | EXPECTED_REVIEW | - |
| POST /connectors/manual/text | 200 | 27.47 |
| POST /connectors/manual/text | 200 | 4.5 |
| POST /connectors/manual/upload | 200 | 17.48 |
| GET /projects/proj_154a8ec4/memory/briefing | 200 | 4.19 |
| GET /projects/proj_154a8ec4/state | 200 | 2.8 |
| GET /projects/proj_154a8ec4/state/history | 200 | 2.75 |
| POST /projects/proj_154a8ec4/agent/sync-excalidraw | 200 | 6.14 |
| GET /projects/proj_154a8ec4/excalidraw | 200 | 3.69 |
| GET /workspace/atlas | 200 | 13.72 |
| GET /projects | 200 | 3.16 |

## Responses

### GET /auth/workspace-access

```json
{
  "status": "active",
  "role": "owner",
  "workspace_id": "ws_default",
  "workspace_name": "Synora Demo Workspace"
}
```

### GET /auth/me

```json
{
  "id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
  "email": "admin@synora.example",
  "name": "Synora Demo Admin",
  "created_at": "2026-10-15T06:10:38.137645+00:00"
}
```

### GET /health/ready

```json
{
  "status": "ready"
}
```

### GET /connectors

```json
[
  {
    "provider": "google_meet",
    "status": "degraded",
    "latency_ms": 0.0073909759521484375,
    "error": "Google OAuth credentials are not fully configured in environment.",
    "details": {
      "configured": false,
      "redirect_uri": "https://synora-oduz.onrender.com/auth/google/callback"
    }
  },
  {
    "provider": "slack",
    "status": "authentication_required",
    "latency_ms": 0.0002384185791015625,
    "error": null,
    "details": {
      "api": "https://slack.com/api",
      "supports_webhooks": true,
      "configured": false,
      "webhook_configured": false
    }
  },
  {
    "provider": "whatsapp",
    "status": "degraded",
    "latency_ms": null,
    "error": null,
    "details": {
      "client": "Baileys (@whiskeysockets/baileys)",
      "protocol": "WhatsApp Web Multi-Device WebSocket",
      "session_id": "unconfigured",
      "session_status": "unconfigured",
      "active_groups_count": null,
      "connected_at": null,
      "last_seen": null
    }
  }
]
```

### GET /projects

```json
[
  {
    "id": "proj_d3908082",
    "workspace_id": "ws_default",
    "name": "Orion Water Demo",
    "description": "Separate sample context for village water tank sensors, pump scheduling, and water level alerts.",
    "project_agent_id": "pagent_454aa2c690aa",
    "current_state_version": 1,
    "created_at": "2026-10-15T06:19:32.344920Z",
    "updated_at": "2026-10-15T06:19:32.344926Z"
  },
  {
    "id": "proj_154a8ec4",
    "workspace_id": "ws_default",
    "name": "Harbor Inventory Demo",
    "description": "Sample project: warehouse inventory, stock movements, supplier intake, and low-stock alerts.",
    "project_agent_id": "pagent_13feedd69e8b",
    "current_state_version": 1,
    "created_at": "2026-10-15T06:13:44.506435Z",
    "updated_at": "2026-10-15T06:13:44.506442Z"
  }
]
```

### GET /meetings

```json
[
  {
    "id": "mtg_2fddb4dadd7e",
    "project_id": "proj_154a8ec4",
    "user_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "provider": "manual_transcript",
    "provider_conference_id": "manual_7d2effccf3",
    "meeting_space_id": null,
    "title": "Harbor Inventory Demo - sample admin acceptance meeting",
    "start_time": "2026-10-15T06:38:10.403862Z",
    "end_time": "2026-10-15T06:38:10.403866Z",
    "status": "ENDED",
    "created_at": "2026-10-15T06:38:10.407408Z",
    "updated_at": "2026-10-15T06:39:30.908378Z"
  }
]
```

### POST /projects/proj_154a8ec4/meetings/mtg_2fddb4dadd7e/process

```json
{
  "success": true,
  "message": "Completed meeting transcript processed into shared project memory and visual notes automatically.",
  "project_id": "proj_154a8ec4",
  "meeting_id": "mtg_2fddb4dadd7e",
  "source": "google_meet",
  "events_ingested": 6,
  "evidence_created": 6,
  "candidates_extracted": 7,
  "proposals_created": 6,
  "conflicts_detected": 0,
  "authoritative_version_before": 2,
  "authoritative_version_after": 2,
  "candidates": [
    {
      "id": "cand_c6802d2dc7c2",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database."
    },
    {
      "id": "cand_e545851ee040",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers."
    },
    {
      "id": "cand_e5ba6057171a",
      "category": "action_item",
      "classification": "ActionItem",
      "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026."
    },
    {
      "id": "cand_99921f6779a6",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments."
    },
    {
      "id": "cand_56f6fb21319c",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes."
    },
    {
      "id": "cand_7c53d1d757b1",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "The Harbor Inventory Demo frontend will use React.",
      "content": "The Harbor Inventory Demo frontend will use React."
    },
    {
      "id": "cand_20841d7664f9",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "A warehouse manager must approve every manual stock correction.",
      "content": "A warehouse manager must approve every manual stock correction."
    }
  ],
  "proposals": [
    {
      "id": "chg_2c1feb34b341",
      "target_section": "decisions",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e"
    },
    {
      "id": "chg_4c2f4ac6240a",
      "target_section": "requirements",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e"
    },
    {
      "id": "chg_4211c22bb15b",
      "target_section": "decisions",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e"
    },
    {
      "id": "chg_6a72f439a3bc",
      "target_section": "requirements",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e"
    },
    {
      "id": "chg_0c92cf3e76f5",
      "target_section": "decisions",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e"
    },
    {
      "id": "chg_b74f21ec089e",
      "target_section": "requirements",
      "operation": "insert",
      "status": "proposed",
      "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e"
    }
  ],
  "conflicts": [],
  "meeting_intelligence": {
    "version": "v2",
    "meeting_id": "mtg_2fddb4dadd7e",
    "provider": "manual_transcript",
    "summary": "3 decisions \u00b7 3 requirements \u00b7 1 action items \u00b7 0 open questions across 1 project",
    "participant_count": 3,
    "participants": [
      "SPEAKER_00",
      "SPEAKER_01",
      "SPEAKER_02"
    ],
    "transcript_entry_count": 6,
    "routing_window_count": 1,
    "segment_count": 1,
    "segments": [
      {
        "segment_id": "mtg_2fddb4dadd7e:seg0",
        "start_time": "2026-10-15T06:38:10.404476+00:00",
        "end_time": "2026-10-15T06:38:10.404713+00:00",
        "entry_count": 6,
        "speakers": [
          "SPEAKER_00",
          "SPEAKER_01",
          "SPEAKER_02"
        ],
        "topics": [
          "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
          "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
          "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
          "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments."
        ],
        "preview": "SPEAKER_00: For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database. SPEAKER_01: Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers. SPEAKER_02: I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "candidate_ids": [
          "cand_c6802d2dc7c2",
          "cand_e545851ee040",
          "cand_e5ba6057171a",
          "cand_99921f6779a6",
          "cand_56f6fb21319c",
          "cand_7c53d1d757b1",
          "cand_20841d7664f9"
        ]
      }
    ],
    "decisions": [
      {
        "id": "cand_c6802d2dc7c2",
        "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
        "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_100632c4cf7e"
        ],
        "owner_hints": [
          "SPEAKER_00"
        ],
        "due_hint": null
      },
      {
        "id": "cand_99921f6779a6",
        "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
        "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_2651f7a404e5"
        ],
        "owner_hints": [
          "SPEAKER_00"
        ],
        "due_hint": null
      },
      {
        "id": "cand_7c53d1d757b1",
        "title": "The Harbor Inventory Demo frontend will use React.",
        "content": "The Harbor Inventory Demo frontend will use React.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_d625fae13f97"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": null
      }
    ],
    "requirements": [
      {
        "id": "cand_e545851ee040",
        "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
        "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_e795674ba6dc"
        ],
        "owner_hints": [
          "SPEAKER_01"
        ],
        "due_hint": null
      },
      {
        "id": "cand_56f6fb21319c",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_729da5e429e4"
        ],
        "owner_hints": [
          "SPEAKER_01"
        ],
        "due_hint": null
      },
      {
        "id": "cand_20841d7664f9",
        "title": "A warehouse manager must approve every manual stock correction.",
        "content": "A warehouse manager must approve every manual stock correction.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_d625fae13f97"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": null
      }
    ],
    "action_items": [
      {
        "id": "cand_e5ba6057171a",
        "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "project_id": "proj_154a8ec4",
        "classification": "ActionItem",
        "category": "action_item",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_3a69ef3aca62"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": "30 October 2026"
      }
    ],
    "open_questions": [],
    "constraints": [],
    "assumptions": [],
    "memory_delta": [
      {
        "project_id": "proj_154a8ec4",
        "version_before": 2,
        "version_after": 2,
        "applied": 0,
        "skipped": 1
      }
    ],
    "source_sync": {
      "retrieval_mode": "completed_meeting_once",
      "intelligence_input": "full_persisted_transcript",
      "google_api_calls_after_persistence": 0,
      "transcript_entry_count": 6
    },
    "generated_at": "2026-10-15T06:42:02.234064+00:00",
    "meeting_canvas": {
      "meeting_id": "mtg_2fddb4dadd7e",
      "artifact": {
        "id": "art_9d40bbc2faab",
        "project_id": "meeting_canvas:mtg_2fddb4dadd7e",
        "tenant_id": "default_tenant",
        "name": "Meeting Notes \u00b7 Harbor Inventory Demo - sample admin acceptance meeting",
        "version": 3,
        "elements": [
          {
            "id": "group_backdrop_0_components",
            "type": "rectangle",
            "x": 52,
            "y": 52,
            "width": 1266,
            "height": 162,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#cbd5e1",
            "backgroundColor": "#f8fafc",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 45,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group",
                "group": "components",
                "evidence_ids": [
                  "ev_100632c4cf7e",
                  "ev_2651f7a404e5",
                  "ev_d625fae13f97",
                  "ev_3a69ef3aca62"
                ],
                "support_type": "explicit",
                "node_count": 4
              }
            }
          },
          {
            "id": "group_label_0_components",
            "type": "text",
            "x": 66,
            "y": 60,
            "width": 1238,
            "height": 16,
            "text": "COMPONENTS",
            "originalText": "COMPONENTS",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#66736a",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group_label",
                "group": "components"
              }
            }
          },
          {
            "id": "group_backdrop_1_roles",
            "type": "rectangle",
            "x": 52,
            "y": 278,
            "width": 276,
            "height": 162,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#bbdbc4",
            "backgroundColor": "#f0fdf4",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 45,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group",
                "group": "roles",
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit",
                "node_count": 1
              }
            }
          },
          {
            "id": "group_label_1_roles",
            "type": "text",
            "x": 66,
            "y": 286,
            "width": 248,
            "height": 16,
            "text": "ROLES",
            "originalText": "ROLES",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#66736a",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group_label",
                "group": "roles"
              }
            }
          },
          {
            "id": "group_backdrop_2_requirements",
            "type": "rectangle",
            "x": 52,
            "y": 504,
            "width": 1266,
            "height": 162,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#bfdbfe",
            "backgroundColor": "#eff6ff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 45,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group",
                "group": "requirements",
                "evidence_ids": [
                  "ev_e795674ba6dc",
                  "ev_729da5e429e4",
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit",
                "node_count": 4
              }
            }
          },
          {
            "id": "group_label_2_requirements",
            "type": "text",
            "x": 66,
            "y": 512,
            "width": 1238,
            "height": 16,
            "text": "REQUIREMENTS",
            "originalText": "REQUIREMENTS",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#66736a",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group_label",
                "group": "requirements"
              }
            }
          },
          {
            "id": "group_backdrop_3_action_items",
            "type": "rectangle",
            "x": 52,
            "y": 730,
            "width": 1266,
            "height": 324,
            "angle": 0,
            "strokeStyle": "dashed",
            "strokeColor": "#fed7aa",
            "backgroundColor": "#fff7ed",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 45,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group",
                "group": "action_items",
                "evidence_ids": [
                  "ev_3a69ef3aca62",
                  "ev_e795674ba6dc",
                  "ev_729da5e429e4"
                ],
                "support_type": "inferred",
                "node_count": 6
              }
            }
          },
          {
            "id": "group_label_3_action_items",
            "type": "text",
            "x": 66,
            "y": 738,
            "width": 1238,
            "height": 16,
            "text": "ACTION ITEMS",
            "originalText": "ACTION ITEMS",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#66736a",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "architecture_group_label",
                "group": "action_items"
              }
            }
          },
          {
            "id": "node_n1",
            "type": "rectangle",
            "x": 80,
            "y": 80,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#d97706",
            "backgroundColor": "#fef3c7",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "components"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n1"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n1",
                "node_type": "datastore",
                "group": "components",
                "emphasis": null,
                "evidence_ids": [
                  "ev_100632c4cf7e"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n1",
            "type": "text",
            "x": 92,
            "y": 114.0,
            "width": 196,
            "height": 24,
            "text": "PostgreSQL",
            "originalText": "PostgreSQL",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n1",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n2",
            "type": "rectangle",
            "x": 410,
            "y": 80,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "components"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n2"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n2",
                "node_type": "service",
                "group": "components",
                "emphasis": null,
                "evidence_ids": [
                  "ev_2651f7a404e5"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n2",
            "type": "text",
            "x": 422,
            "y": 114.0,
            "width": 196,
            "height": 24,
            "text": "FastAPI API",
            "originalText": "FastAPI API",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n2",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n3",
            "type": "rectangle",
            "x": 740,
            "y": 80,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "components"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n3"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n3",
                "node_type": "frontend",
                "group": "components",
                "emphasis": null,
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n3",
            "type": "text",
            "x": 752,
            "y": 114.0,
            "width": 196,
            "height": 24,
            "text": "React Frontend",
            "originalText": "React Frontend",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n3",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n4",
            "type": "rectangle",
            "x": 1070,
            "y": 80,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "components"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n4"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n4",
                "node_type": "ui_component",
                "group": "components",
                "emphasis": null,
                "evidence_ids": [
                  "ev_3a69ef3aca62"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n4",
            "type": "text",
            "x": 1082,
            "y": 114.0,
            "width": 196,
            "height": 24,
            "text": "Stock Dashboard",
            "originalText": "Stock Dashboard",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n4",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n5",
            "type": "rectangle",
            "x": 80,
            "y": 306,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "roles"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n5"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n5",
                "node_type": "role",
                "group": "roles",
                "emphasis": null,
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n5",
            "type": "text",
            "x": 92,
            "y": 340.0,
            "width": 196,
            "height": 24,
            "text": "Warehouse Manager",
            "originalText": "Warehouse Manager",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n5",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n6",
            "type": "rectangle",
            "x": 80,
            "y": 532,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "requirements"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n6"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n6",
                "node_type": "process",
                "group": "requirements",
                "emphasis": null,
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n6",
            "type": "text",
            "x": 92,
            "y": 566.0,
            "width": 196,
            "height": 24,
            "text": "Audit Logs",
            "originalText": "Audit Logs",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n6",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n7",
            "type": "rectangle",
            "x": 410,
            "y": 532,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "requirements"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n7"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n7",
                "node_type": "process",
                "group": "requirements",
                "emphasis": null,
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n7",
            "type": "text",
            "x": 422,
            "y": 566.0,
            "width": 196,
            "height": 24,
            "text": "Low\u2011stock Alerts",
            "originalText": "Low\u2011stock Alerts",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n7",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n8",
            "type": "rectangle",
            "x": 740,
            "y": 532,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "requirements"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n8"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n8",
                "node_type": "process",
                "group": "requirements",
                "emphasis": null,
                "evidence_ids": [
                  "ev_729da5e429e4"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n8",
            "type": "text",
            "x": 752,
            "y": 566.0,
            "width": 196,
            "height": 24,
            "text": "Shipping Blocker",
            "originalText": "Shipping Blocker",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n8",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n9",
            "type": "rectangle",
            "x": 1070,
            "y": 532,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "requirements"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n9"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n9",
                "node_type": "process",
                "group": "requirements",
                "emphasis": null,
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n9",
            "type": "text",
            "x": 1082,
            "y": 559.0,
            "width": 196,
            "height": 38,
            "text": "Manual Stock Correction\nApproval",
            "originalText": "Manual Stock Correction\nApproval",
            "fontSize": 13,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n9",
            "lineHeight": 1.25,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n10",
            "type": "rectangle",
            "x": 80,
            "y": 758,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "dashed",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n10"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n10",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [],
                "support_type": "inferred"
              }
            }
          },
          {
            "id": "label_n10",
            "type": "text",
            "x": 92,
            "y": 785.0,
            "width": 196,
            "height": 38,
            "text": "Implement PostgreSQL\nschema",
            "originalText": "Implement PostgreSQL\nschema",
            "fontSize": 13,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n10",
            "lineHeight": 1.25,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n11",
            "type": "rectangle",
            "x": 410,
            "y": 758,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "dashed",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n11"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n11",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [],
                "support_type": "inferred"
              }
            }
          },
          {
            "id": "label_n11",
            "type": "text",
            "x": 422,
            "y": 785.0,
            "width": 196,
            "height": 38,
            "text": "Develop FastAPI\nendpoints",
            "originalText": "Develop FastAPI\nendpoints",
            "fontSize": 13,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n11",
            "lineHeight": 1.25,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n12",
            "type": "rectangle",
            "x": 740,
            "y": 758,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "dashed",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n12"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n12",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [],
                "support_type": "inferred"
              }
            }
          },
          {
            "id": "label_n12",
            "type": "text",
            "x": 752,
            "y": 792.0,
            "width": 196,
            "height": 24,
            "text": "Create React UI",
            "originalText": "Create React UI",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n12",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n13",
            "type": "rectangle",
            "x": 1070,
            "y": 758,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n13"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n13",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [
                  "ev_3a69ef3aca62"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n13",
            "type": "text",
            "x": 1082,
            "y": 792.0,
            "width": 196,
            "height": 24,
            "text": "Build stock dashboard",
            "originalText": "Build stock dashboard",
            "fontSize": 15,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n13",
            "lineHeight": 1.25,
            "baseline": 14,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n14",
            "type": "rectangle",
            "x": 80,
            "y": 920,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n14"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n14",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n14",
            "type": "text",
            "x": 92,
            "y": 948.0,
            "width": 196,
            "height": 36,
            "text": "Implement audit logging",
            "originalText": "Implement audit logging",
            "fontSize": 13,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n14",
            "lineHeight": 1.25,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "node_n15",
            "type": "rectangle",
            "x": 410,
            "y": 920,
            "width": 220,
            "height": 92,
            "angle": 0,
            "strokeStyle": "solid",
            "strokeColor": "#0f766e",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 100,
            "groupIds": [
              "action_items"
            ],
            "roundness": {
              "type": 3
            },
            "boundElements": [
              {
                "type": "text",
                "id": "label_n15"
              }
            ],
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_id": "n15",
                "node_type": "action_item",
                "group": "action_items",
                "emphasis": null,
                "evidence_ids": [
                  "ev_729da5e429e4"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "label_n15",
            "type": "text",
            "x": 422,
            "y": 947.0,
            "width": 196,
            "height": 38,
            "text": "Set up shipping blocker\nlogic",
            "originalText": "Set up shipping blocker\nlogic",
            "fontSize": 13,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": "node_n15",
            "lineHeight": 1.25,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false
          },
          {
            "id": "edge_0_n1_n2",
            "type": "arrow",
            "x": 300,
            "y": 126.0,
            "width": 110,
            "height": 1,
            "points": [
              [
                0,
                0
              ],
              [
                110,
                0.0
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "dashed",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n1",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n1",
                "semantic_target": "n2",
                "evidence_ids": [],
                "support_type": "inferred"
              }
            }
          },
          {
            "id": "edge_label_0_n1_n2",
            "type": "text",
            "x": 307.0,
            "y": 114.0,
            "width": 96,
            "height": 20,
            "text": "stores data",
            "originalText": "stores data",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n1",
                "target": "n2"
              }
            }
          },
          {
            "id": "edge_1_n2_n3",
            "type": "arrow",
            "x": 630,
            "y": 126.0,
            "width": 110,
            "height": 1,
            "points": [
              [
                0,
                0
              ],
              [
                110,
                0.0
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "dashed",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n3",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n2",
                "semantic_target": "n3",
                "evidence_ids": [],
                "support_type": "inferred"
              }
            }
          },
          {
            "id": "edge_label_1_n2_n3",
            "type": "text",
            "x": 637.0,
            "y": 114.0,
            "width": 96,
            "height": 20,
            "text": "serves",
            "originalText": "serves",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n2",
                "target": "n3"
              }
            }
          },
          {
            "id": "edge_2_n3_n4",
            "type": "arrow",
            "x": 960,
            "y": 126.0,
            "width": 110,
            "height": 1,
            "points": [
              [
                0,
                0
              ],
              [
                110,
                0.0
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n3",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n4",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n3",
                "semantic_target": "n4",
                "evidence_ids": [
                  "ev_3a69ef3aca62"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_2_n3_n4",
            "type": "text",
            "x": 967.0,
            "y": 114.0,
            "width": 96,
            "height": 20,
            "text": "displays",
            "originalText": "displays",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n3",
                "target": "n4"
              }
            }
          },
          {
            "id": "edge_3_n5_n7",
            "type": "arrow",
            "x": 190.0,
            "y": 398,
            "width": 330.0,
            "height": 134,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                81.0
              ],
              [
                330.0,
                81.0
              ],
              [
                330.0,
                134
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n5",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n7",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n5",
                "semantic_target": "n7",
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_3_n5_n7",
            "type": "text",
            "x": 293.0,
            "y": 467.0,
            "width": 96,
            "height": 20,
            "text": "receives alerts",
            "originalText": "receives alerts",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n5",
                "target": "n7"
              }
            }
          },
          {
            "id": "edge_4_n5_n8",
            "type": "arrow",
            "x": 190.0,
            "y": 398,
            "width": 660.0,
            "height": 134,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                95.0
              ],
              [
                660.0,
                95.0
              ],
              [
                660.0,
                134
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n5",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n8",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n5",
                "semantic_target": "n8",
                "evidence_ids": [
                  "ev_729da5e429e4"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_4_n5_n8",
            "type": "text",
            "x": 444.0,
            "y": 481.0,
            "width": 96,
            "height": 20,
            "text": "enforces blocker",
            "originalText": "enforces blocker",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n5",
                "target": "n8"
              }
            }
          },
          {
            "id": "edge_5_n5_n9",
            "type": "arrow",
            "x": 190.0,
            "y": 398,
            "width": 990.0,
            "height": 134,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                39.0
              ],
              [
                990.0,
                39.0
              ],
              [
                990.0,
                134
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n5",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n9",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n5",
                "semantic_target": "n9",
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_5_n5_n9",
            "type": "text",
            "x": 665.0,
            "y": 425.0,
            "width": 96,
            "height": 20,
            "text": "approves corrections",
            "originalText": "approves corrections",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n5",
                "target": "n9"
              }
            }
          },
          {
            "id": "edge_6_n2_n6",
            "type": "arrow",
            "x": 520.0,
            "y": 172,
            "width": 330.0,
            "height": 360,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                166.0
              ],
              [
                -330.0,
                166.0
              ],
              [
                -330.0,
                360
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n6",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n2",
                "semantic_target": "n6",
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_6_n2_n6",
            "type": "text",
            "x": 293.0,
            "y": 326.0,
            "width": 96,
            "height": 20,
            "text": "records",
            "originalText": "records",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n2",
                "target": "n6"
              }
            }
          },
          {
            "id": "edge_7_n2_n7",
            "type": "arrow",
            "x": 520.0,
            "y": 172,
            "width": 1,
            "height": 360,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                180.0
              ],
              [
                0.0,
                180.0
              ],
              [
                0.0,
                360
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n7",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n2",
                "semantic_target": "n7",
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_7_n2_n7",
            "type": "text",
            "x": 472.0,
            "y": 340.0,
            "width": 96,
            "height": 20,
            "text": "triggers",
            "originalText": "triggers",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n2",
                "target": "n7"
              }
            }
          },
          {
            "id": "edge_8_n2_n8",
            "type": "arrow",
            "x": 520.0,
            "y": 172,
            "width": 330.0,
            "height": 360,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                194.0
              ],
              [
                330.0,
                194.0
              ],
              [
                330.0,
                360
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n8",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n2",
                "semantic_target": "n8",
                "evidence_ids": [
                  "ev_729da5e429e4"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_8_n2_n8",
            "type": "text",
            "x": 623.0,
            "y": 354.0,
            "width": 96,
            "height": 20,
            "text": "blocks shipping",
            "originalText": "blocks shipping",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n2",
                "target": "n8"
              }
            }
          },
          {
            "id": "edge_9_n2_n9",
            "type": "arrow",
            "x": 520.0,
            "y": 172,
            "width": 660.0,
            "height": 360,
            "points": [
              [
                0,
                0
              ],
              [
                0,
                208.0
              ],
              [
                660.0,
                208.0
              ],
              [
                660.0,
                360
              ]
            ],
            "strokeColor": "#173f35",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "solid",
            "roughness": 1,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "startBinding": {
              "elementId": "node_n2",
              "focus": 0,
              "gap": 6
            },
            "endBinding": {
              "elementId": "node_n9",
              "focus": 0,
              "gap": 6
            },
            "endArrowhead": "arrow",
            "isDeleted": false,
            "customData": {
              "visual": {
                "semantic_source": "n2",
                "semantic_target": "n9",
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "edge_label_9_n2_n9",
            "type": "text",
            "x": 774.0,
            "y": 368.0,
            "width": 96,
            "height": 20,
            "text": "requires approval",
            "originalText": "requires approval",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "lineHeight": 1.15,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#425248",
            "backgroundColor": "#ffffff",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 1,
            "opacity": 90,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "relationship_label",
                "source": "n2",
                "target": "n9"
              }
            }
          },
          {
            "id": "notes_page_e46a52f143f1_0",
            "type": "rectangle",
            "x": 1410,
            "y": 80,
            "width": 560,
            "height": 586,
            "angle": 0,
            "strokeColor": "#8a8a8a",
            "backgroundColor": "#fffdf7",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "project_notes_page",
                "semantic_id": "project_notes",
                "page": 1
              }
            }
          },
          {
            "id": "lbl_notes_hdr_e46a52f143f1",
            "type": "text",
            "x": 1434,
            "y": 104,
            "width": 512,
            "height": 32,
            "text": "Harbor Inventory Demo - Meeting Notes",
            "originalText": "Harbor Inventory Demo - Meeting Notes",
            "fontSize": 19,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.2,
            "baseline": 18,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "project_notes_title",
                "semantic_id": "project_notes"
              }
            }
          },
          {
            "id": "note_section_640d87e741e6_header",
            "type": "text",
            "x": 1434,
            "y": 140,
            "width": 512,
            "height": 20,
            "text": "Decisions",
            "originalText": "Decisions",
            "fontSize": 14,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.2,
            "baseline": 13,
            "autoResize": false,
            "strokeColor": "#1f4d40",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_section_header",
                "section_id": "s1",
                "evidence_ids": [],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_section_640d87e741e6_body",
            "type": "rectangle",
            "x": 1422,
            "y": 136,
            "width": 536,
            "height": 180,
            "angle": 0,
            "strokeColor": "#e2e6e1",
            "backgroundColor": "#fbfdfb",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_section_body",
                "section_id": "s1",
                "evidence_ids": [],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_9a0aa3081772_text",
            "type": "text",
            "x": 1438,
            "y": 172,
            "width": 504,
            "height": 34,
            "text": "PostgreSQL selected as the primary inventory database.",
            "originalText": "PostgreSQL selected as the primary inventory database.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b1",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_100632c4cf7e"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_4f985455720e_text",
            "type": "text",
            "x": 1438,
            "y": 218,
            "width": 504,
            "height": 38,
            "text": "FastAPI will be used for the API, exposing authenticated\nendpoints for inventory adjustments.",
            "originalText": "FastAPI will be used for the API, exposing authenticated\nendpoints for inventory adjustments.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b2",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_2651f7a404e5"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_62397ac9eedd_text",
            "type": "text",
            "x": 1438,
            "y": 268,
            "width": 504,
            "height": 34,
            "text": "React will be the frontend framework.",
            "originalText": "React will be the frontend framework.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b3",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_section_4205714cdfe1_header",
            "type": "text",
            "x": 1434,
            "y": 312,
            "width": 512,
            "height": 20,
            "text": "Requirements",
            "originalText": "Requirements",
            "fontSize": 14,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.2,
            "baseline": 13,
            "autoResize": false,
            "strokeColor": "#1f4d40",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_section_header",
                "section_id": "s2",
                "evidence_ids": [],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_section_4205714cdfe1_body",
            "type": "rectangle",
            "x": 1422,
            "y": 308,
            "width": 536,
            "height": 222,
            "angle": 0,
            "strokeColor": "#e2e6e1",
            "backgroundColor": "#fbfdfb",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "roundness": {
              "type": 3
            },
            "boundElements": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_section_body",
                "section_id": "s2",
                "evidence_ids": [],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_dee0b50b7fb1_text",
            "type": "text",
            "x": 1438,
            "y": 344,
            "width": 504,
            "height": 34,
            "text": "Stock movement audit logs are required.",
            "originalText": "Stock movement audit logs are required.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b4",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_cd454da60405_text",
            "type": "text",
            "x": 1438,
            "y": 390,
            "width": 504,
            "height": 34,
            "text": "Low\u2011stock alerts for warehouse managers.",
            "originalText": "Low\u2011stock alerts for warehouse managers.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b5",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_e795674ba6dc"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_9343bfbf4ff4_text",
            "type": "text",
            "x": 1438,
            "y": 436,
            "width": 504,
            "height": 34,
            "text": "Shipping must be blocked until inventory reconciliation passes.",
            "originalText": "Shipping must be blocked until inventory reconciliation passes.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b6",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_729da5e429e4"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "note_block_70a6fd466422_text",
            "type": "text",
            "x": 1438,
            "y": 482,
            "width": 504,
            "height": 34,
            "text": "Warehouse manager must approve every manual stock correction.",
            "originalText": "Warehouse manager must approve every manual stock correction.",
            "fontSize": 12,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.4,
            "baseline": 12,
            "autoResize": false,
            "strokeColor": "#202522",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "note_block",
                "block_id": "b7",
                "block_type": "paragraph",
                "evidence_ids": [
                  "ev_d625fae13f97"
                ],
                "support_type": "explicit"
              }
            }
          },
          {
            "id": "notes_footer_e46a52f143f1",
            "type": "text",
            "x": 1434,
            "y": 632,
            "width": 512,
            "height": 27,
            "text": "Maintained automatically from project memory \u2022 rechecked every\n30 seconds",
            "originalText": "Maintained automatically from project memory \u2022 rechecked every\n30 seconds",
            "fontSize": 9,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "lineHeight": 1.2,
            "baseline": 9,
            "autoResize": false,
            "strokeColor": "#777a76",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "roughness": 0,
            "opacity": 100,
            "angle": 0,
            "groupIds": [],
            "isDeleted": false,
            "customData": {
              "visual": {
                "type": "project_notes_footer"
              }
            }
          }
        ],
        "app_state": {
          "theme": "light",
          "viewBackgroundColor": "#ffffff",
          "meeting_canvas": {
            "meeting_id": "mtg_2fddb4dadd7e",
            "ai_status": "ai",
            "plan_fingerprint": "bb1b95c384861062d76906559b448be728673d25ba24b340470df48bfffd35ff",
            "evidence_ids": [
              "ev_100632c4cf7e",
              "ev_e795674ba6dc",
              "ev_3a69ef3aca62",
              "ev_2651f7a404e5",
              "ev_729da5e429e4",
              "ev_d625fae13f97"
            ],
            "transcript_entry_count": 6,
            "batches": 1,
            "batches_ai": 1,
            "verification": {
              "checked": 15,
              "verified": 11,
              "unverified": [
                {
                  "element_id": "label_n10",
                  "excerpt": "Implement PostgreSQL\nschema",
                  "score": 0.33
                },
                {
                  "element_id": "label_n12",
                  "excerpt": "Create React UI",
                  "score": 0.33
                },
                {
                  "element_id": "label_n14",
                  "excerpt": "Implement audit logging",
                  "score": 0.33
                },
                {
                  "element_id": "label_n15",
                  "excerpt": "Set up shipping blocker\nlogic",
                  "score": 0.2
                }
              ],
              "unverified_total": 4,
              "version": 2
            }
          }
        },
        "extracted_nodes": [],
        "created_at": "2026-10-15T06:39:32.669018Z",
        "updated_at": "2026-10-15T06:42:13.623008Z"
      },
      "synced": true,
      "revision_number": 3,
      "ai_status": "ai",
      "plan_fingerprint": "bb1b95c384861062d76906559b448be728673d25ba24b340470df48bfffd35ff",
      "evidence_count": 6,
      "transcript_entry_count": 6,
      "batches": 1,
      "batches_ai": 1,
      "verification": {
        "checked": 15,
        "verified": 11,
        "unverified": [
          {
            "element_id": "label_n10",
            "excerpt": "Implement PostgreSQL\nschema",
            "score": 0.33
          },
          {
            "element_id": "label_n12",
            "excerpt": "Create React UI",
            "score": 0.33
          },
          {
            "element_id": "label_n14",
            "excerpt": "Implement audit logging",
            "score": 0.33
          },
          {
            "element_id": "label_n15",
            "excerpt": "Set up shipping blocker\nlogic",
            "score": 0.2
          }
        ],
        "unverified_total": 4,
        "version": 2
      }
    }
  }
}
```

### GET /meetings/mtg_2fddb4dadd7e

```json
{
  "id": "mtg_2fddb4dadd7e",
  "project_id": "proj_154a8ec4",
  "user_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
  "provider": "manual_transcript",
  "provider_conference_id": "manual_7d2effccf3",
  "meeting_space_id": null,
  "title": "Harbor Inventory Demo - sample admin acceptance meeting",
  "start_time": "2026-10-15T06:38:10.403862Z",
  "end_time": "2026-10-15T06:38:10.403866Z",
  "status": "ENDED",
  "created_at": "2026-10-15T06:38:10.407408Z",
  "updated_at": "2026-10-15T06:42:02.411905Z",
  "participants": [
    {
      "id": "part_mtg_2fddb4dadd7e_speaker_00_bd10",
      "meeting_id": "mtg_2fddb4dadd7e",
      "provider_participant_id": "part_speaker_00",
      "display_name": "SPEAKER_00",
      "email": null,
      "created_at": "2026-10-15T06:38:10.595264Z"
    },
    {
      "id": "part_mtg_2fddb4dadd7e_speaker_01_f740",
      "meeting_id": "mtg_2fddb4dadd7e",
      "provider_participant_id": "part_speaker_01",
      "display_name": "SPEAKER_01",
      "email": null,
      "created_at": "2026-10-15T06:38:10.595272Z"
    },
    {
      "id": "part_mtg_2fddb4dadd7e_speaker_02_f7f8",
      "meeting_id": "mtg_2fddb4dadd7e",
      "provider_participant_id": "part_speaker_02",
      "display_name": "SPEAKER_02",
      "email": null,
      "created_at": "2026-10-15T06:38:10.595273Z"
    }
  ],
  "transcripts": [
    {
      "id": "trsc_106d0564313e",
      "meeting_id": "mtg_2fddb4dadd7e",
      "provider": "manual_transcript",
      "provider_transcript_id": "trsc_c884a04d07",
      "state": "AVAILABLE",
      "start_time": "2026-10-15T06:38:10.404363Z",
      "end_time": "2026-10-15T06:38:10.404365Z",
      "docs_destination_url": null,
      "created_at": "2026-10-15T06:38:10.783282Z",
      "entries": [
        {
          "id": "tent_6bb5f93a94c5",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_0",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_00_bd10",
          "participant_display_name": null,
          "text": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404476Z",
          "end_time": "2026-10-15T06:38:10.404478Z",
          "created_at": "2026-10-15T06:38:10.971732Z"
        },
        {
          "id": "tent_b9b6abc06957",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_1",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_01_f740",
          "participant_display_name": null,
          "text": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404546Z",
          "end_time": "2026-10-15T06:38:10.404547Z",
          "created_at": "2026-10-15T06:38:10.971740Z"
        },
        {
          "id": "tent_fc157060040a",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_2",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_02_f7f8",
          "participant_display_name": null,
          "text": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404588Z",
          "end_time": "2026-10-15T06:38:10.404589Z",
          "created_at": "2026-10-15T06:38:10.971742Z"
        },
        {
          "id": "tent_9c846b894d44",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_3",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_00_bd10",
          "participant_display_name": null,
          "text": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404634Z",
          "end_time": "2026-10-15T06:38:10.404635Z",
          "created_at": "2026-10-15T06:38:10.971744Z"
        },
        {
          "id": "tent_0a3756c2f02b",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_4",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_01_f740",
          "participant_display_name": null,
          "text": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404673Z",
          "end_time": "2026-10-15T06:38:10.404674Z",
          "created_at": "2026-10-15T06:38:10.971746Z"
        },
        {
          "id": "tent_afed1d26c8b8",
          "transcript_id": "trsc_106d0564313e",
          "provider_entry_id": "entry_mtg_2fddb4dadd7e_5",
          "participant_id": "part_mtg_2fddb4dadd7e_speaker_02_f7f8",
          "participant_display_name": null,
          "text": "The Harbor Inventory Demo frontend will use React. A warehouse manager must approve every manual stock correction.",
          "language_code": "en-US",
          "start_time": "2026-10-15T06:38:10.404712Z",
          "end_time": "2026-10-15T06:38:10.404713Z",
          "created_at": "2026-10-15T06:38:10.971747Z"
        }
      ]
    }
  ],
  "session_intelligence": {
    "version": "v2",
    "meeting_id": "mtg_2fddb4dadd7e",
    "provider": "manual_transcript",
    "summary": "3 decisions \u00b7 3 requirements \u00b7 1 action items \u00b7 0 open questions across 1 project",
    "participant_count": 3,
    "participants": [
      "SPEAKER_00",
      "SPEAKER_01",
      "SPEAKER_02"
    ],
    "transcript_entry_count": 6,
    "routing_window_count": 1,
    "segment_count": 1,
    "segments": [
      {
        "segment_id": "mtg_2fddb4dadd7e:seg0",
        "start_time": "2026-10-15T06:38:10.404476+00:00",
        "end_time": "2026-10-15T06:38:10.404713+00:00",
        "entry_count": 6,
        "speakers": [
          "SPEAKER_00",
          "SPEAKER_01",
          "SPEAKER_02"
        ],
        "topics": [
          "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
          "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
          "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
          "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments."
        ],
        "preview": "SPEAKER_00: For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database. SPEAKER_01: Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers. SPEAKER_02: I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "candidate_ids": [
          "cand_c6802d2dc7c2",
          "cand_e545851ee040",
          "cand_e5ba6057171a",
          "cand_99921f6779a6",
          "cand_56f6fb21319c",
          "cand_7c53d1d757b1",
          "cand_20841d7664f9"
        ]
      }
    ],
    "decisions": [
      {
        "id": "cand_c6802d2dc7c2",
        "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
        "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_100632c4cf7e"
        ],
        "owner_hints": [
          "SPEAKER_00"
        ],
        "due_hint": null
      },
      {
        "id": "cand_99921f6779a6",
        "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
        "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_2651f7a404e5"
        ],
        "owner_hints": [
          "SPEAKER_00"
        ],
        "due_hint": null
      },
      {
        "id": "cand_7c53d1d757b1",
        "title": "The Harbor Inventory Demo frontend will use React.",
        "content": "The Harbor Inventory Demo frontend will use React.",
        "project_id": "proj_154a8ec4",
        "classification": "Decision",
        "category": "decision_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_d625fae13f97"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": null
      }
    ],
    "requirements": [
      {
        "id": "cand_e545851ee040",
        "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
        "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_e795674ba6dc"
        ],
        "owner_hints": [
          "SPEAKER_01"
        ],
        "due_hint": null
      },
      {
        "id": "cand_56f6fb21319c",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_729da5e429e4"
        ],
        "owner_hints": [
          "SPEAKER_01"
        ],
        "due_hint": null
      },
      {
        "id": "cand_20841d7664f9",
        "title": "A warehouse manager must approve every manual stock correction.",
        "content": "A warehouse manager must approve every manual stock correction.",
        "project_id": "proj_154a8ec4",
        "classification": "Requirement",
        "category": "requirement_candidate",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_d625fae13f97"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": null
      }
    ],
    "action_items": [
      {
        "id": "cand_e5ba6057171a",
        "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
        "project_id": "proj_154a8ec4",
        "classification": "ActionItem",
        "category": "action_item",
        "confidence": 0.9,
        "evidence_ids": [
          "ev_3a69ef3aca62"
        ],
        "owner_hints": [
          "SPEAKER_02"
        ],
        "due_hint": "30 October 2026"
      }
    ],
    "open_questions": [],
    "constraints": [],
    "assumptions": [],
    "memory_delta": [
      {
        "project_id": "proj_154a8ec4",
        "version_before": 2,
        "version_after": 2,
        "applied": 0,
        "skipped": 1
      }
    ],
    "source_sync": {
      "retrieval_mode": "completed_meeting_once",
      "intelligence_input": "full_persisted_transcript",
      "google_api_calls_after_persistence": 0,
      "transcript_entry_count": 6
    },
    "generated_at": "2026-10-15T06:42:02.234064+00:00"
  }
}
```

### GET /projects/proj_154a8ec4/meetings/mtg_2fddb4dadd7e/intelligence

```json
{
  "project_id": "proj_154a8ec4",
  "meeting_id": "mtg_2fddb4dadd7e",
  "total_candidates": 8,
  "candidates": [
    {
      "id": "cand_c6802d2dc7c2",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_100632c4cf7e"
      ],
      "status": "proposed"
    },
    {
      "id": "cand_e545851ee040",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_e795674ba6dc"
      ],
      "status": "proposed"
    },
    {
      "id": "cand_99921f6779a6",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_2651f7a404e5"
      ],
      "status": "proposed"
    },
    {
      "id": "cand_7c53d1d757b1",
      "category": "decision_candidate",
      "classification": "Decision",
      "title": "The Harbor Inventory Demo frontend will use React.",
      "content": "The Harbor Inventory Demo frontend will use React.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_d625fae13f97"
      ],
      "status": "proposed"
    },
    {
      "id": "cand_20841d7664f9",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "A warehouse manager must approve every manual stock correction.",
      "content": "A warehouse manager must approve every manual stock correction.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_d625fae13f97"
      ],
      "status": "proposed"
    },
    {
      "id": "cand_e5ba6057171a",
      "category": "action_item",
      "classification": "ActionItem",
      "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_3a69ef3aca62"
      ],
      "status": "approved"
    },
    {
      "id": "cand_ccec942505f3",
      "category": "constraint",
      "classification": "Proposal",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "status": "approved"
    },
    {
      "id": "cand_56f6fb21319c",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "confidence": 0.9,
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "status": "proposed"
    }
  ],
  "agent_runs": [
    {
      "agent_run_id": "run_d2ab3ab09e74",
      "model": "synesis-intelligence-v1",
      "status": "completed",
      "latency_ms": 2764.5256519317627,
      "created_at": "2026-10-15T06:38:39.655498+00:00"
    },
    {
      "agent_run_id": "run_a4c114dbb2f1",
      "model": "synesis-intelligence-v1",
      "status": "completed",
      "latency_ms": 3477.672815322876,
      "created_at": "2026-10-15T06:41:35.576821+00:00"
    }
  ]
}
```

### GET /projects/proj_154a8ec4/knowledge

```json
[
  {
    "id": "cand_56f6fb21319c",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "requirement_candidate",
    "classification": "Requirement",
    "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
    "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_729da5e429e4"
    ],
    "status": "proposed",
    "agent_run_id": "run_a4c114dbb2f1",
    "created_at": "2026-10-15T06:41:37.165937Z",
    "updated_at": "2026-10-15T06:41:42.097782Z"
  },
  {
    "id": "cand_20841d7664f9",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "requirement_candidate",
    "classification": "Requirement",
    "title": "A warehouse manager must approve every manual stock correction.",
    "content": "A warehouse manager must approve every manual stock correction.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_d625fae13f97"
    ],
    "status": "proposed",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260349Z",
    "updated_at": "2026-10-15T06:39:02.921182Z"
  },
  {
    "id": "cand_7c53d1d757b1",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "decision_candidate",
    "classification": "Decision",
    "title": "The Harbor Inventory Demo frontend will use React.",
    "content": "The Harbor Inventory Demo frontend will use React.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_d625fae13f97"
    ],
    "status": "proposed",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260343Z",
    "updated_at": "2026-10-15T06:39:00.108824Z"
  },
  {
    "id": "cand_ccec942505f3",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "constraint",
    "classification": "Proposal",
    "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
    "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_729da5e429e4"
    ],
    "status": "approved",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260337Z",
    "updated_at": "2026-10-15T06:40:28.905029Z"
  },
  {
    "id": "cand_99921f6779a6",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "decision_candidate",
    "classification": "Decision",
    "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
    "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_2651f7a404e5"
    ],
    "status": "proposed",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260330Z",
    "updated_at": "2026-10-15T06:38:56.946216Z"
  },
  {
    "id": "cand_e5ba6057171a",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "action_item",
    "classification": "ActionItem",
    "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
    "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_3a69ef3aca62"
    ],
    "status": "approved",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260324Z",
    "updated_at": "2026-10-15T06:39:06.618976Z"
  },
  {
    "id": "cand_e545851ee040",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "requirement_candidate",
    "classification": "Requirement",
    "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
    "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_e795674ba6dc"
    ],
    "status": "proposed",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260317Z",
    "updated_at": "2026-10-15T06:38:53.780785Z"
  },
  {
    "id": "cand_c6802d2dc7c2",
    "project_id": "proj_154a8ec4",
    "meeting_id": "mtg_2fddb4dadd7e",
    "category": "decision_candidate",
    "classification": "Decision",
    "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
    "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
    "confidence": 0.9,
    "evidence_ids": [
      "ev_100632c4cf7e"
    ],
    "status": "proposed",
    "agent_run_id": "run_d2ab3ab09e74",
    "created_at": "2026-10-15T06:38:41.260305Z",
    "updated_at": "2026-10-15T06:38:50.945513Z"
  }
]
```

### GET /projects/proj_154a8ec4/state/proposals

```json
[
  {
    "id": "chg_6a72f439a3bc",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_56f6fb21319c",
    "state_version_before": 2,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "requirements",
    "value": {
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    },
    "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_729da5e429e4"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:41:42.272844Z",
    "resolved_at": null
  },
  {
    "id": "chg_b74f21ec089e",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_20841d7664f9",
    "state_version_before": 1,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "requirements",
    "value": {
      "title": "A warehouse manager must approve every manual stock correction.",
      "content": "A warehouse manager must approve every manual stock correction.",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "evidence_ids": [
        "ev_d625fae13f97"
      ]
    },
    "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_d625fae13f97"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:39:03.096334Z",
    "resolved_at": null
  },
  {
    "id": "chg_0c92cf3e76f5",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_7c53d1d757b1",
    "state_version_before": 1,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "decisions",
    "value": {
      "title": "The Harbor Inventory Demo frontend will use React.",
      "content": "The Harbor Inventory Demo frontend will use React.",
      "category": "decision_candidate",
      "classification": "Decision",
      "evidence_ids": [
        "ev_d625fae13f97"
      ]
    },
    "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_d625fae13f97"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:39:00.284172Z",
    "resolved_at": null
  },
  {
    "id": "chg_4211c22bb15b",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_99921f6779a6",
    "state_version_before": 1,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "decisions",
    "value": {
      "title": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "content": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "category": "decision_candidate",
      "classification": "Decision",
      "evidence_ids": [
        "ev_2651f7a404e5"
      ]
    },
    "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_2651f7a404e5"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:38:57.121504Z",
    "resolved_at": null
  },
  {
    "id": "chg_4c2f4ac6240a",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_e545851ee040",
    "state_version_before": 1,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "requirements",
    "value": {
      "title": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "content": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "evidence_ids": [
        "ev_e795674ba6dc"
      ]
    },
    "reason": "Candidate Requirement extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_e795674ba6dc"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:38:53.956864Z",
    "resolved_at": null
  },
  {
    "id": "chg_2c1feb34b341",
    "project_id": "proj_154a8ec4",
    "candidate_id": "cand_c6802d2dc7c2",
    "state_version_before": 1,
    "state_version_after": null,
    "operation": "insert",
    "target_section": "decisions",
    "value": {
      "title": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "content": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "category": "decision_candidate",
      "classification": "Decision",
      "evidence_ids": [
        "ev_100632c4cf7e"
      ]
    },
    "reason": "Candidate Decision extracted from meeting mtg_2fddb4dadd7e",
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "evidence_ids": [
      "ev_100632c4cf7e"
    ],
    "approval_status": "proposed",
    "created_at": "2026-10-15T06:38:51.121728Z",
    "resolved_at": null
  }
]
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 2,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:40:28.551198Z"
}
```

### POST /projects/proj_154a8ec4/state/proposals/chg_6a72f439a3bc/approve

```json
{
  "id": "pver_0ae774b33731",
  "project_id": "proj_154a8ec4",
  "version_number": 3,
  "snapshot": {
    "project_id": "proj_154a8ec4",
    "version": 3,
    "title": "Project",
    "vision": "Build an evidence-backed software product.",
    "requirements": [
      {
        "id": "req_001",
        "source_candidate_id": "cand_56f6fb21319c",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "evidence_ids": [
          "ev_729da5e429e4"
        ]
      }
    ],
    "architecture": [],
    "agent_workflow": [
      "BA",
      "Project",
      "Functional",
      "Tech",
      "Frappe"
    ],
    "decisions": [],
    "constraints": [
      {
        "id": "mem_chg_dcb4a2968733",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "evidence_ids": [
          "ev_729da5e429e4"
        ],
        "source_candidate_id": "cand_ccec942505f3"
      }
    ],
    "assumptions": [],
    "open_questions": [],
    "updated_at": "2026-10-15T06:42:49.095919+00:00"
  },
  "reason": "Approved change chg_6a72f439a3bc: Candidate Requirement extracted from meeting mtg_2fddb4dadd7e (Note: Approve synthetic sample meeting acceptance data.)",
  "change_summary": {
    "change_id": "chg_6a72f439a3bc",
    "section": "requirements",
    "operation": "insert",
    "actor": "usr_neon_8b041c12ea687af343f68f3276144c7e"
  },
  "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
  "created_at": "2026-10-15T06:42:49.802634Z"
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 3,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:42:49.095919Z"
}
```

### Stale proposal remains pending for re-evaluation

```json
{
  "proposal_id": "chg_b74f21ec089e",
  "proposed_version": 1,
  "current_version": 3
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 3,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:42:49.095919Z"
}
```

### Stale proposal remains pending for re-evaluation

```json
{
  "proposal_id": "chg_0c92cf3e76f5",
  "proposed_version": 1,
  "current_version": 3
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 3,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:42:49.095919Z"
}
```

### Stale proposal remains pending for re-evaluation

```json
{
  "proposal_id": "chg_4211c22bb15b",
  "proposed_version": 1,
  "current_version": 3
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 3,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:42:49.095919Z"
}
```

### Stale proposal remains pending for re-evaluation

```json
{
  "proposal_id": "chg_4c2f4ac6240a",
  "proposed_version": 1,
  "current_version": 3
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 3,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:42:49.095919Z"
}
```

### Stale proposal remains pending for re-evaluation

```json
{
  "proposal_id": "chg_2c1feb34b341",
  "proposed_version": 1,
  "current_version": 3
}
```

### POST /connectors/manual/text

```json
{
  "outcome": "resolved",
  "source": "manual_text",
  "source_event_id": "manual_text_b45f2bd8694c8d5d30450c588d4f56b0ce4cfca02324f0af27eb8a000beff74c",
  "project_id": "proj_154a8ec4",
  "evidence_id": "ev_3140389402c8",
  "meeting_id": null,
  "unknown_item_id": null,
  "candidates_created": 1,
  "conflicts_detected": 0,
  "ai_status": "ai",
  "reason": "Connector is bound to project 'proj_154a8ec4'",
  "project_ids": [],
  "segments": [],
  "artifact_id": null
}
```

### POST /connectors/manual/text

```json
{
  "outcome": "duplicate",
  "source": "manual_text",
  "source_event_id": "manual_text_b45f2bd8694c8d5d30450c588d4f56b0ce4cfca02324f0af27eb8a000beff74c",
  "project_id": "proj_154a8ec4",
  "evidence_id": null,
  "meeting_id": null,
  "unknown_item_id": null,
  "candidates_created": 0,
  "conflicts_detected": 0,
  "ai_status": "ai_unavailable",
  "reason": "Event already processed (idempotent replay)",
  "project_ids": [],
  "segments": [],
  "artifact_id": null
}
```

### POST /connectors/manual/upload

```json
{
  "outcome": "resolved",
  "source": "file_upload",
  "source_event_id": "file_upload_ddecd6186092e894d8f7af4685346d298ef40c9489dfc3dcdd53b1d40ff8ce9d",
  "project_id": "proj_154a8ec4",
  "evidence_id": "ev_1838f4f0564c",
  "meeting_id": null,
  "unknown_item_id": null,
  "candidates_created": 0,
  "conflicts_detected": 0,
  "ai_status": "ai",
  "reason": "Connector is bound to project 'proj_154a8ec4'",
  "project_ids": [],
  "segments": [],
  "artifact_id": "art_0304554c49a8cf4d24cc5eb572b212418eaf9be8"
}
```

### GET /projects/proj_154a8ec4/memory/briefing

```json
{
  "tenant_id": "default_tenant",
  "project_id": "proj_154a8ec4",
  "state_version": 4,
  "assembled_for_agent": "project_briefing",
  "project_state": {
    "project_id": "proj_154a8ec4",
    "version": 4,
    "title": "Project",
    "vision": "Build an evidence-backed software product.",
    "constraints": [
      {
        "id": "mem_chg_dcb4a2968733",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "evidence_ids": [
          "ev_729da5e429e4"
        ],
        "source_candidate_id": "cand_ccec942505f3"
      }
    ],
    "decisions": [],
    "open_questions": [],
    "requirements": [
      {
        "id": "req_001",
        "source_candidate_id": "cand_56f6fb21319c",
        "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "evidence_ids": [
          "ev_729da5e429e4"
        ]
      },
      {
        "source": "manual_text",
        "source_candidate_id": "cand_865ac7b478a4",
        "evidence_ids": [
          "ev_3140389402c8"
        ],
        "created_at": "2026-10-15T06:43:14.739029+00:00",
        "id": "req_mem_47ec01c15e",
        "title": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
        "content": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments."
      }
    ],
    "architecture": []
  },
  "context_metadata": {
    "token_budget": 6000,
    "max_serialized_bytes": 18000,
    "estimated_tokens": 2166,
    "serialized_bytes": 6498,
    "token_estimate_method": "utf8_bytes_divided_by_3",
    "omitted_items": {},
    "excerpted_items": 0,
    "complete": true,
    "evidence_is_source_material": true
  },
  "conflicts": [],
  "knowledge": [
    {
      "id": "cand_865ac7b478a4",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "content": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "confidence": 0.9,
      "status": "approved",
      "meeting_id": null,
      "evidence_ids": [
        "ev_3140389402c8"
      ],
      "created_at": "2026-10-15T06:43:14.739029+00:00",
      "retrieval_score": 0.0
    },
    {
      "id": "cand_56f6fb21319c",
      "category": "requirement_candidate",
      "classification": "Requirement",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "confidence": 0.9,
      "status": "approved",
      "meeting_id": "mtg_2fddb4dadd7e",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "created_at": "2026-10-15T06:41:37.165937+00:00",
      "retrieval_score": 0.0
    },
    {
      "id": "cand_ccec942505f3",
      "category": "constraint",
      "classification": "Proposal",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "confidence": 0.9,
      "status": "approved",
      "meeting_id": "mtg_2fddb4dadd7e",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "created_at": "2026-10-15T06:38:41.260337+00:00",
      "retrieval_score": 0.0
    },
    {
      "id": "cand_e5ba6057171a",
      "category": "action_item",
      "classification": "ActionItem",
      "title": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "content": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "confidence": 0.9,
      "status": "approved",
      "meeting_id": "mtg_2fddb4dadd7e",
      "evidence_ids": [
        "ev_3a69ef3aca62"
      ],
      "created_at": "2026-10-15T06:38:41.260324+00:00",
      "retrieval_score": 0.0
    }
  ],
  "evidence": [
    {
      "id": "ev_3140389402c8",
      "source": "manual_text",
      "source_event_id": "evt_71439e88c37e",
      "meeting_id": null,
      "transcript_id": null,
      "transcript_entry_id": null,
      "speaker": "usr_neon_8b041c12ea687af343f68f3276144c7e",
      "text": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "occurred_at": "2026-10-15T06:43:10.992529+00:00"
    },
    {
      "id": "ev_729da5e429e4",
      "source": "google_meet",
      "source_event_id": "evt_7e884548a53d",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_0a3756c2f02b",
      "speaker": "SPEAKER_01",
      "text": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "occurred_at": "2026-10-15T06:38:10.404673+00:00"
    },
    {
      "id": "ev_3a69ef3aca62",
      "source": "google_meet",
      "source_event_id": "evt_4a5329255459",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_fc157060040a",
      "speaker": "SPEAKER_02",
      "text": "I will build the Harbor Inventory Demo stock dashboard by 30 October 2026.",
      "occurred_at": "2026-10-15T06:38:10.404588+00:00"
    },
    {
      "id": "ev_1838f4f0564c",
      "source": "file_upload",
      "source_event_id": "evt_66d944a7eeba",
      "meeting_id": null,
      "transcript_id": null,
      "transcript_entry_id": null,
      "speaker": "usr_neon_8b041c12ea687af343f68f3276144c7e",
      "text": "Harbor Inventory Demo requires the audit log to retain a reference to the original supplier delivery CSV.",
      "occurred_at": "2026-10-15T06:43:42.950228+00:00"
    },
    {
      "id": "ev_d625fae13f97",
      "source": "google_meet",
      "source_event_id": "evt_7c33f766d399",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_afed1d26c8b8",
      "speaker": "SPEAKER_02",
      "text": "The Harbor Inventory Demo frontend will use React. A warehouse manager must approve every manual stock correction.",
      "occurred_at": "2026-10-15T06:38:10.404712+00:00"
    },
    {
      "id": "ev_2651f7a404e5",
      "source": "google_meet",
      "source_event_id": "evt_1e122d733ffa",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_9c846b894d44",
      "speaker": "SPEAKER_00",
      "text": "The Harbor Inventory Demo API will use FastAPI and expose authenticated endpoints for inventory adjustments.",
      "occurred_at": "2026-10-15T06:38:10.404634+00:00"
    },
    {
      "id": "ev_e795674ba6dc",
      "source": "google_meet",
      "source_event_id": "evt_ed62a7a92f36",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_b9b6abc06957",
      "speaker": "SPEAKER_01",
      "text": "Harbor Inventory Demo requires stock movement audit logs and low-stock alerts for warehouse managers.",
      "occurred_at": "2026-10-15T06:38:10.404546+00:00"
    },
    {
      "id": "ev_100632c4cf7e",
      "source": "google_meet",
      "source_event_id": "evt_4f56a54efcf0",
      "meeting_id": "mtg_2fddb4dadd7e",
      "transcript_id": "trsc_106d0564313e",
      "transcript_entry_id": "tent_6bb5f93a94c5",
      "speaker": "SPEAKER_00",
      "text": "For Harbor Inventory Demo, we have decided to use PostgreSQL as the primary inventory database.",
      "occurred_at": "2026-10-15T06:38:10.404476+00:00"
    }
  ],
  "prior_agent_outputs": []
}
```

### GET /projects/proj_154a8ec4/state

```json
{
  "project_id": "proj_154a8ec4",
  "current_version": 4,
  "title": "Project",
  "vision": "Build an evidence-backed software product.",
  "requirements": [
    {
      "id": "req_001",
      "source_candidate_id": "cand_56f6fb21319c",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ]
    },
    {
      "source": "manual_text",
      "source_candidate_id": "cand_865ac7b478a4",
      "evidence_ids": [
        "ev_3140389402c8"
      ],
      "created_at": "2026-10-15T06:43:14.739029+00:00",
      "id": "req_mem_47ec01c15e",
      "title": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "content": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments."
    }
  ],
  "architecture": [],
  "agent_workflow": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "decisions": [],
  "constraints": [
    {
      "id": "mem_chg_dcb4a2968733",
      "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "evidence_ids": [
        "ev_729da5e429e4"
      ],
      "source_candidate_id": "cand_ccec942505f3"
    }
  ],
  "assumptions": [],
  "open_questions": [],
  "updated_at": "2026-10-15T06:43:17.734366Z"
}
```

### GET /projects/proj_154a8ec4/state/history

```json
[
  {
    "id": "pver_7b33bce90938",
    "project_id": "proj_154a8ec4",
    "version_number": 4,
    "snapshot": {
      "project_id": "proj_154a8ec4",
      "version": 4,
      "title": "Project",
      "vision": "Build an evidence-backed software product.",
      "requirements": [
        {
          "id": "req_001",
          "source_candidate_id": "cand_56f6fb21319c",
          "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "evidence_ids": [
            "ev_729da5e429e4"
          ]
        },
        {
          "source": "manual_text",
          "source_candidate_id": "cand_865ac7b478a4",
          "evidence_ids": [
            "ev_3140389402c8"
          ],
          "created_at": "2026-10-15T06:43:14.739029+00:00",
          "id": "req_mem_47ec01c15e",
          "title": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
          "content": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments."
        }
      ],
      "architecture": [],
      "agent_workflow": [
        "BA",
        "Project",
        "Functional",
        "Tech",
        "Frappe"
      ],
      "decisions": [],
      "constraints": [
        {
          "id": "mem_chg_dcb4a2968733",
          "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "evidence_ids": [
            "ev_729da5e429e4"
          ],
          "source_candidate_id": "cand_ccec942505f3"
        }
      ],
      "assumptions": [],
      "open_questions": [],
      "updated_at": "2026-10-15T06:43:17.734366+00:00"
    },
    "reason": "Automatic project memory sync from manual_text.",
    "change_summary": {
      "action": "memory_auto_sync",
      "source": "manual_text",
      "candidate_ids": [
        "cand_865ac7b478a4"
      ],
      "skipped_candidate_ids": []
    },
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "created_at": "2026-10-15T06:43:18.109817Z"
  },
  {
    "id": "pver_0ae774b33731",
    "project_id": "proj_154a8ec4",
    "version_number": 3,
    "snapshot": {
      "project_id": "proj_154a8ec4",
      "version": 3,
      "title": "Project",
      "vision": "Build an evidence-backed software product.",
      "requirements": [
        {
          "id": "req_001",
          "source_candidate_id": "cand_56f6fb21319c",
          "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "evidence_ids": [
            "ev_729da5e429e4"
          ]
        }
      ],
      "architecture": [],
      "agent_workflow": [
        "BA",
        "Project",
        "Functional",
        "Tech",
        "Frappe"
      ],
      "decisions": [],
      "constraints": [
        {
          "id": "mem_chg_dcb4a2968733",
          "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "evidence_ids": [
            "ev_729da5e429e4"
          ],
          "source_candidate_id": "cand_ccec942505f3"
        }
      ],
      "assumptions": [],
      "open_questions": [],
      "updated_at": "2026-10-15T06:42:49.095919+00:00"
    },
    "reason": "Approved change chg_6a72f439a3bc: Candidate Requirement extracted from meeting mtg_2fddb4dadd7e (Note: Approve synthetic sample meeting acceptance data.)",
    "change_summary": {
      "change_id": "chg_6a72f439a3bc",
      "section": "requirements",
      "operation": "insert",
      "actor": "usr_neon_8b041c12ea687af343f68f3276144c7e"
    },
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "created_at": "2026-10-15T06:42:49.802634Z"
  },
  {
    "id": "pver_10551fce625c",
    "project_id": "proj_154a8ec4",
    "version_number": 2,
    "snapshot": {
      "project_id": "proj_154a8ec4",
      "version": 2,
      "title": "Project",
      "vision": "Build an evidence-backed software product.",
      "requirements": [],
      "architecture": [],
      "agent_workflow": [
        "BA",
        "Project",
        "Functional",
        "Tech",
        "Frappe"
      ],
      "decisions": [],
      "constraints": [
        {
          "id": "mem_chg_dcb4a2968733",
          "title": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "content": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
          "evidence_ids": [
            "ev_729da5e429e4"
          ],
          "source_candidate_id": "cand_ccec942505f3"
        }
      ],
      "assumptions": [],
      "open_questions": [],
      "updated_at": "2026-10-15T06:40:28.551198+00:00"
    },
    "reason": "Approved change chg_dcb4a2968733: Unconfirmed proposal requires review. (Note: Approve synthetic sample meeting acceptance data.)",
    "change_summary": {
      "change_id": "chg_dcb4a2968733",
      "section": "constraints",
      "operation": "insert",
      "actor": "usr_neon_8b041c12ea687af343f68f3276144c7e"
    },
    "actor_id": "usr_neon_8b041c12ea687af343f68f3276144c7e",
    "created_at": "2026-10-15T06:40:29.257760Z"
  },
  {
    "id": "pver_54d5209227aa",
    "project_id": "proj_154a8ec4",
    "version_number": 1,
    "snapshot": {
      "project_id": "proj_154a8ec4",
      "version": 1,
      "title": "Project",
      "vision": "Build an evidence-backed software product.",
      "requirements": [],
      "architecture": [],
      "agent_workflow": [
        "BA",
        "Project",
        "Functional",
        "Tech",
        "Frappe"
      ],
      "decisions": [],
      "constraints": [],
      "assumptions": [],
      "open_questions": [],
      "updated_at": "2026-10-15T06:13:46.122273+00:00"
    },
    "reason": "Initial baseline project state created",
    "change_summary": {
      "action": "initialize"
    },
    "actor_id": "system",
    "created_at": "2026-10-15T06:13:46.302430Z"
  }
]
```

### POST /projects/proj_154a8ec4/agent/sync-excalidraw

```json
{
  "id": "art_7fe7de0f77d5",
  "project_id": "proj_154a8ec4",
  "tenant_id": "default_tenant",
  "name": "Harbor Inventory Demo Living Architecture Canvas",
  "version": 4,
  "elements": [
    {
      "type": "text",
      "x": 80.0,
      "y": 40.0,
      "width": 350.0,
      "height": 24.0,
      "angle": 0,
      "strokeColor": "#1d4ed8",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100001,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "lbl_reqs_header",
      "text": "ACTIVE REQUIREMENTS & SCOPE",
      "fontSize": 14,
      "fontFamily": 1,
      "textAlign": "left"
    },
    {
      "type": "rectangle",
      "x": 80.0,
      "y": 70.0,
      "width": 225.0,
      "height": 85.0,
      "angle": 0,
      "strokeColor": "#3b82f6",
      "backgroundColor": "#eff6ff",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 100002,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_box_1"
    },
    {
      "type": "text",
      "x": 90.0,
      "y": 80.0,
      "width": 205.0,
      "height": 65.0,
      "angle": 0,
      "strokeColor": "#1e3a8a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100003,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_txt_1",
      "text": "REQUIREMENT\nWe must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "fontSize": 10,
      "fontFamily": 1,
      "textAlign": "left",
      "containerId": "req_box_1"
    },
    {
      "type": "rectangle",
      "x": 325.0,
      "y": 70.0,
      "width": 225.0,
      "height": 85.0,
      "angle": 0,
      "strokeColor": "#3b82f6",
      "backgroundColor": "#eff6ff",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 100004,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_box_2"
    },
    {
      "type": "text",
      "x": 335.0,
      "y": 80.0,
      "width": 205.0,
      "height": 65.0,
      "angle": 0,
      "strokeColor": "#1e3a8a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100005,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_txt_2",
      "text": "REQUIREMENT\nHarbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "fontSize": 10,
      "fontFamily": 1,
      "textAlign": "left",
      "containerId": "req_box_2"
    }
  ],
  "app_state": {
    "living_canvas": {
      "ai_status": "ai",
      "representation": "mixed",
      "diagram_created": true,
      "plan_fingerprint": "1b525865e206d51ba4b64a76600ffd10fcf52fac4ad0c573968d8577167afae7",
      "memory_version": 2,
      "evidence_ids": [
        "ev_d625fae13f97",
        "ev_729da5e429e4",
        "ev_2651f7a404e5",
        "ev_3a69ef3aca62",
        "ev_e795674ba6dc",
        "ev_100632c4cf7e"
      ],
      "notes_sections": 0,
      "visualizations": 1,
      "verification": {
        "checked": 14,
        "verified": 11,
        "unverified": [
          {
            "element_id": "label_n_manager",
            "excerpt": "Manager approval\nworkflow",
            "score": 0.33
          },
          {
            "element_id": "edge_label_6_n_reconcile_n_shipping",
            "excerpt": "unblocks when passes",
            "score": 0.33
          },
          {
            "element_id": "visual_749d0d9deae8_95e9679161_label",
            "excerpt": "Manager approval\nworkflow",
            "score": 0.33
          }
        ],
        "unverified_total": 3
      }
    }
  },
  "extracted_nodes": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "created_at": "2026-10-15T06:13:47.544647Z",
  "updated_at": "2026-10-15T06:44:11.063407Z"
}
```

### GET /projects/proj_154a8ec4/excalidraw

```json
{
  "id": "art_7fe7de0f77d5",
  "project_id": "proj_154a8ec4",
  "tenant_id": "default_tenant",
  "name": "Harbor Inventory Demo Living Architecture Canvas",
  "version": 4,
  "elements": [
    {
      "type": "text",
      "x": 80.0,
      "y": 40.0,
      "width": 350.0,
      "height": 24.0,
      "angle": 0,
      "strokeColor": "#1d4ed8",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100001,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "lbl_reqs_header",
      "text": "ACTIVE REQUIREMENTS & SCOPE",
      "fontSize": 14,
      "fontFamily": 1,
      "textAlign": "left"
    },
    {
      "type": "rectangle",
      "x": 80.0,
      "y": 70.0,
      "width": 225.0,
      "height": 85.0,
      "angle": 0,
      "strokeColor": "#3b82f6",
      "backgroundColor": "#eff6ff",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 100002,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_box_1"
    },
    {
      "type": "text",
      "x": 90.0,
      "y": 80.0,
      "width": 205.0,
      "height": 65.0,
      "angle": 0,
      "strokeColor": "#1e3a8a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100003,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_txt_1",
      "text": "REQUIREMENT\nWe must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
      "fontSize": 10,
      "fontFamily": 1,
      "textAlign": "left",
      "containerId": "req_box_1"
    },
    {
      "type": "rectangle",
      "x": 325.0,
      "y": 70.0,
      "width": 225.0,
      "height": 85.0,
      "angle": 0,
      "strokeColor": "#3b82f6",
      "backgroundColor": "#eff6ff",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": {
        "type": 3
      },
      "seed": 100004,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_box_2"
    },
    {
      "type": "text",
      "x": 335.0,
      "y": 80.0,
      "width": 205.0,
      "height": 65.0,
      "angle": 0,
      "strokeColor": "#1e3a8a",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 1,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "roundness": null,
      "seed": 100005,
      "version": 1,
      "versionNonce": 1,
      "isDeleted": false,
      "boundElements": null,
      "updated": 1,
      "link": null,
      "locked": false,
      "id": "req_txt_2",
      "text": "REQUIREMENT\nHarbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
      "fontSize": 10,
      "fontFamily": 1,
      "textAlign": "left",
      "containerId": "req_box_2"
    }
  ],
  "app_state": {
    "living_canvas": {
      "ai_status": "ai",
      "representation": "mixed",
      "diagram_created": true,
      "plan_fingerprint": "1b525865e206d51ba4b64a76600ffd10fcf52fac4ad0c573968d8577167afae7",
      "memory_version": 2,
      "evidence_ids": [
        "ev_d625fae13f97",
        "ev_729da5e429e4",
        "ev_2651f7a404e5",
        "ev_3a69ef3aca62",
        "ev_e795674ba6dc",
        "ev_100632c4cf7e"
      ],
      "notes_sections": 0,
      "visualizations": 1,
      "verification": {
        "checked": 14,
        "verified": 11,
        "unverified": [
          {
            "element_id": "label_n_manager",
            "excerpt": "Manager approval\nworkflow",
            "score": 0.33
          },
          {
            "element_id": "edge_label_6_n_reconcile_n_shipping",
            "excerpt": "unblocks when passes",
            "score": 0.33
          },
          {
            "element_id": "visual_749d0d9deae8_95e9679161_label",
            "excerpt": "Manager approval\nworkflow",
            "score": 0.33
          }
        ],
        "unverified_total": 3
      }
    }
  },
  "extracted_nodes": [
    "BA",
    "Project",
    "Functional",
    "Tech",
    "Frappe"
  ],
  "created_at": "2026-10-15T06:13:47.544647Z",
  "updated_at": "2026-10-15T06:44:11.063407Z"
}
```

### GET /workspace/atlas

```json
{
  "artifact": {
    "id": "art_95c483a5d7e0",
    "project_id": "proj_workspace_atlas",
    "tenant_id": "default_tenant",
    "name": "Synora Project Atlas",
    "version": 8,
    "elements": [
      {
        "id": "atlas_c1035d49a5e1c321",
        "type": "text",
        "x": 80,
        "y": 12,
        "width": 4422,
        "height": 34.6,
        "text": "SYNORA \u2022 PROJECT ATLAS",
        "originalText": "SYNORA \u2022 PROJECT ATLAS",
        "fontSize": 22,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 22,
        "autoResize": false,
        "strokeColor": "#26362b",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "global_header"
          }
        }
      },
      {
        "id": "atlas_74e0a9335c0dfe96",
        "type": "text",
        "x": 80,
        "y": 39,
        "width": 4422,
        "height": 19.0,
        "text": "One living workspace \u2022 architecture first \u2022 evidence-backed knowledge \u2022 human attention only when context is unresolved",
        "originalText": "One living workspace \u2022 architecture first \u2022 evidence-backed knowledge \u2022 human attention only when context is unresolved",
        "fontSize": 10,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#68756b",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "global_header"
          }
        }
      },
      {
        "id": "atlas_d61d9f6a0da5cf14",
        "type": "rectangle",
        "x": 80,
        "y": 60,
        "width": 1361,
        "height": 900,
        "angle": 0,
        "strokeColor": "#d9c7a3",
        "backgroundColor": "#fffdf8",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_09473dc645832364",
        "type": "rectangle",
        "x": 102,
        "y": 82,
        "width": 1317,
        "height": 146,
        "angle": 0,
        "strokeColor": "#b45309",
        "backgroundColor": "#fff7e8",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_57a04a09dd715645",
        "type": "text",
        "x": 126,
        "y": 102,
        "width": 1269,
        "height": 38.5,
        "text": "CONTEXT INBOX",
        "originalText": "CONTEXT INBOX",
        "fontSize": 25,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 25,
        "autoResize": false,
        "strokeColor": "#78350f",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "unknown_context"
          }
        }
      },
      {
        "id": "atlas_d4e15b7534fa90a1",
        "type": "text",
        "x": 126,
        "y": 144,
        "width": 1269,
        "height": 24.0,
        "text": "Human attention only when the AI cannot safely place evidence",
        "originalText": "Human attention only when the AI cannot safely place evidence",
        "fontSize": 12,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 12,
        "autoResize": false,
        "strokeColor": "#8a6a41",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "unknown_context"
          }
        }
      },
      {
        "id": "atlas_6e9391a8a36a540e",
        "type": "text",
        "x": 126,
        "y": 173,
        "width": 1269,
        "height": 20.3,
        "text": "0 pending",
        "originalText": "0 pending",
        "fontSize": 11,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 11,
        "autoResize": false,
        "strokeColor": "#9a7b4c",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "unknown_context"
          }
        }
      },
      {
        "id": "atlas_32c0e22bfe1ad493",
        "type": "text",
        "x": 150,
        "y": 274,
        "width": 1221,
        "height": 50.0,
        "text": "All source evidence is placed.",
        "originalText": "All source evidence is placed.",
        "fontSize": 18,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 18,
        "autoResize": false,
        "strokeColor": "#66736a",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "unknown_context_empty"
          }
        }
      },
      {
        "id": "atlas_1aeb6080f4d5f1ec",
        "type": "rectangle",
        "x": 1554,
        "y": 60,
        "width": 1361,
        "height": 610,
        "angle": 0,
        "strokeColor": "#d8ded6",
        "backgroundColor": "#ffffff",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_782386cd663a6459",
        "type": "rectangle",
        "x": 1576,
        "y": 82,
        "width": 1317,
        "height": 116,
        "angle": 0,
        "strokeColor": "#355a3c",
        "backgroundColor": "#eef6ee",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_217a1e73b8c198ed",
        "type": "text",
        "x": 1600,
        "y": 102,
        "width": 1269,
        "height": 37.2,
        "text": "Harbor Inventory Demo",
        "originalText": "Harbor Inventory Demo",
        "fontSize": 24,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 24,
        "autoResize": false,
        "strokeColor": "#1f3a24",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_header",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_44a107c06165aca5",
        "type": "text",
        "x": 1600,
        "y": 140,
        "width": 1269,
        "height": 20.0,
        "text": "FREE-FORM PROJECT CANVAS",
        "originalText": "FREE-FORM PROJECT CANVAS",
        "fontSize": 9,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#506353",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_canvas_mode",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_3cfec3a9fca6c690",
        "type": "text",
        "x": 1600,
        "y": 164,
        "width": 1269,
        "height": 19.0,
        "text": "Project state v4 \u2022 canvas v4",
        "originalText": "Project state v4 \u2022 canvas v4",
        "fontSize": 10,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#66736a",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_canvas_version",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "type": "text",
        "x": 1588.0,
        "y": 226.0,
        "width": 350.0,
        "height": 24.0,
        "angle": 0,
        "strokeColor": "#1d4ed8",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": null,
        "roundness": null,
        "seed": 100001,
        "version": 1,
        "versionNonce": 1,
        "isDeleted": false,
        "boundElements": null,
        "updated": 1,
        "link": null,
        "locked": false,
        "id": "atlas_e8ee3e6944a9acee",
        "text": "ACTIVE REQUIREMENTS & SCOPE",
        "fontSize": 14.0,
        "fontFamily": 1,
        "textAlign": "left",
        "customData": {
          "atlas": {
            "project_id": "proj_154a8ec4",
            "type": "project_canvas_element"
          }
        }
      },
      {
        "type": "rectangle",
        "x": 1588.0,
        "y": 256.0,
        "width": 225.0,
        "height": 85.0,
        "angle": 0,
        "strokeColor": "#3b82f6",
        "backgroundColor": "#eff6ff",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": null,
        "roundness": {
          "type": 3
        },
        "seed": 100002,
        "version": 1,
        "versionNonce": 1,
        "isDeleted": false,
        "boundElements": null,
        "updated": 1,
        "link": null,
        "locked": false,
        "id": "atlas_3f308c55cf1d535b",
        "customData": {
          "atlas": {
            "project_id": "proj_154a8ec4",
            "type": "project_canvas_element"
          }
        }
      },
      {
        "type": "text",
        "x": 1598.0,
        "y": 266.0,
        "width": 205.0,
        "height": 65.0,
        "angle": 0,
        "strokeColor": "#1e3a8a",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": null,
        "roundness": null,
        "seed": 100003,
        "version": 1,
        "versionNonce": 1,
        "isDeleted": false,
        "boundElements": null,
        "updated": 1,
        "link": null,
        "locked": false,
        "id": "atlas_f7366c4bc7baff33",
        "text": "REQUIREMENT\nWe must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "fontSize": 10.0,
        "fontFamily": 1,
        "textAlign": "left",
        "containerId": "atlas_3f308c55cf1d535b",
        "customData": {
          "atlas": {
            "project_id": "proj_154a8ec4",
            "type": "project_canvas_element"
          }
        }
      },
      {
        "type": "rectangle",
        "x": 1833.0,
        "y": 256.0,
        "width": 225.0,
        "height": 85.0,
        "angle": 0,
        "strokeColor": "#3b82f6",
        "backgroundColor": "#eff6ff",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": null,
        "roundness": {
          "type": 3
        },
        "seed": 100004,
        "version": 1,
        "versionNonce": 1,
        "isDeleted": false,
        "boundElements": null,
        "updated": 1,
        "link": null,
        "locked": false,
        "id": "atlas_cfe97775b9390da5",
        "customData": {
          "atlas": {
            "project_id": "proj_154a8ec4",
            "type": "project_canvas_element"
          }
        }
      },
      {
        "type": "text",
        "x": 1843.0,
        "y": 266.0,
        "width": 205.0,
        "height": 65.0,
        "angle": 0,
        "strokeColor": "#1e3a8a",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": null,
        "roundness": null,
        "seed": 100005,
        "version": 1,
        "versionNonce": 1,
        "isDeleted": false,
        "boundElements": null,
        "updated": 1,
        "link": null,
        "locked": false,
        "id": "atlas_afecd12a32a5ae0c",
        "text": "REQUIREMENT\nHarbor Inventory Demo requires supplier delivery CSV import with a preview before committing stock adjustments.",
        "fontSize": 10.0,
        "fontFamily": 1,
        "textAlign": "left",
        "containerId": "atlas_cfe97775b9390da5",
        "customData": {
          "atlas": {
            "project_id": "proj_154a8ec4",
            "type": "project_canvas_element"
          }
        }
      },
      {
        "id": "atlas_1f430e1b3f9851eb",
        "type": "line",
        "x": 1588,
        "y": 369.0,
        "width": 1293,
        "height": 0,
        "points": [
          [
            0,
            0
          ],
          [
            1293,
            0
          ]
        ],
        "strokeColor": "#d7ddd6",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 0,
        "opacity": 100,
        "angle": 0,
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "notes_divider",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_8c027880de98273d",
        "type": "text",
        "x": 1588,
        "y": 387.0,
        "width": 1293,
        "height": 20.0,
        "text": "Requirements",
        "originalText": "Requirements",
        "fontSize": 10,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#68756b",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "notes_section_label",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_2b337c1172d4a3b1",
        "type": "rectangle",
        "x": 1588,
        "y": 413.0,
        "width": 1293,
        "height": 46.3,
        "angle": 0,
        "strokeColor": "#d8ded6",
        "backgroundColor": "#fbfdfb",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note",
            "project_id": "proj_154a8ec4",
            "section": "Requirements"
          }
        }
      },
      {
        "id": "atlas_2b337c1172d4a3b1-title",
        "type": "text",
        "x": 1600,
        "y": 421.0,
        "width": 1269,
        "height": 20.3,
        "text": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "originalText": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "fontSize": 11,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 11,
        "autoResize": false,
        "strokeColor": "#1f3a24",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note_title",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_e0643a673ae2e041",
        "type": "rectangle",
        "x": 1588,
        "y": 471.3,
        "width": 1293,
        "height": 46.3,
        "angle": 0,
        "strokeColor": "#d8ded6",
        "backgroundColor": "#fbfdfb",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note",
            "project_id": "proj_154a8ec4",
            "section": "Requirements"
          }
        }
      },
      {
        "id": "atlas_e0643a673ae2e041-title",
        "type": "text",
        "x": 1600,
        "y": 479.3,
        "width": 1269,
        "height": 20.3,
        "text": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committi",
        "originalText": "Harbor Inventory Demo requires supplier delivery CSV import with a preview before committi",
        "fontSize": 11,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 11,
        "autoResize": false,
        "strokeColor": "#1f3a24",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note_title",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_2a9f66ee7ad8bef5",
        "type": "text",
        "x": 1588,
        "y": 529.6,
        "width": 1293,
        "height": 20.0,
        "text": "Constraints",
        "originalText": "Constraints",
        "fontSize": 10,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#68756b",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "notes_section_label",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_b6acc99102258154",
        "type": "rectangle",
        "x": 1588,
        "y": 555.6,
        "width": 1293,
        "height": 46.3,
        "angle": 0,
        "strokeColor": "#d8ded6",
        "backgroundColor": "#fbfdfb",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note",
            "project_id": "proj_154a8ec4",
            "section": "Constraints"
          }
        }
      },
      {
        "id": "atlas_b6acc99102258154-title",
        "type": "text",
        "x": 1600,
        "y": 563.6,
        "width": 1269,
        "height": 20.3,
        "text": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "originalText": "We must block shipping in Harbor Inventory Demo until inventory reconciliation passes.",
        "fontSize": 11,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 11,
        "autoResize": false,
        "strokeColor": "#1f3a24",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "knowledge_note_title",
            "project_id": "proj_154a8ec4"
          }
        }
      },
      {
        "id": "atlas_17d0ab36e4af64c6",
        "type": "rectangle",
        "x": 3028,
        "y": 60,
        "width": 1361,
        "height": 520,
        "angle": 0,
        "strokeColor": "#d8ded6",
        "backgroundColor": "#ffffff",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_259b997eee34b536",
        "type": "rectangle",
        "x": 3050,
        "y": 82,
        "width": 1317,
        "height": 116,
        "angle": 0,
        "strokeColor": "#355a3c",
        "backgroundColor": "#eef6ee",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "roundness": {
          "type": 3
        },
        "boundElements": [],
        "isDeleted": false,
        "customData": {}
      },
      {
        "id": "atlas_9a29fa5ece19fb2a",
        "type": "text",
        "x": 3074,
        "y": 102,
        "width": 1269,
        "height": 37.2,
        "text": "Orion Water Demo",
        "originalText": "Orion Water Demo",
        "fontSize": 24,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 24,
        "autoResize": false,
        "strokeColor": "#1f3a24",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_header",
            "project_id": "proj_d3908082"
          }
        }
      },
      {
        "id": "atlas_d96b0d428e2ddc8b",
        "type": "text",
        "x": 3074,
        "y": 140,
        "width": 1269,
        "height": 20.0,
        "text": "FREE-FORM PROJECT CANVAS",
        "originalText": "FREE-FORM PROJECT CANVAS",
        "fontSize": 9,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#506353",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_canvas_mode",
            "project_id": "proj_d3908082"
          }
        }
      },
      {
        "id": "atlas_88b967ffcd29ae30",
        "type": "text",
        "x": 3074,
        "y": 164,
        "width": 1269,
        "height": 19.0,
        "text": "Project state v1 \u2022 canvas v1",
        "originalText": "Project state v1 \u2022 canvas v1",
        "fontSize": 10,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 10,
        "autoResize": false,
        "strokeColor": "#66736a",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_canvas_version",
            "project_id": "proj_d3908082"
          }
        }
      },
      {
        "id": "atlas_259b9ea371e6805b",
        "type": "text",
        "x": 3062,
        "y": 250,
        "width": 1293,
        "height": 60.0,
        "text": "This project has no visual content yet. Synora will shape the canvas from project memory as relevant knowledge arrives.",
        "originalText": "This project has no visual content yet. Synora will shape the canvas from project memory as relevant knowledge arrives.",
        "fontSize": 12,
        "fontFamily": 1,
        "textAlign": "left",
        "verticalAlign": "top",
        "lineHeight": 1.25,
        "baseline": 12,
        "autoResize": false,
        "strokeColor": "#738177",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 1,
        "opacity": 100,
        "angle": 0,
        "groupIds": [],
        "isDeleted": false,
        "customData": {
          "atlas": {
            "type": "project_canvas_empty",
            "project_id": "proj_d3908082"
          }
        }
      }
    ],
    "app_state": {
      "viewBackgroundColor": "#f7f8f5",
      "gridSize": 20,
      "theme": "light",
      "atlas_fingerprint": "b3baf8537cfce3f8540a8feaa88fe709653034b1dad5b719869e7ea192f1ad06",
      "atlas_slots": {
        "proj_154a8ec4": 1,
        "proj_d3908082": 2
      },
      "atlas_versioned_at": "2026-10-15T06:44:22.007042+00:00"
    },
    "extracted_nodes": [
      "Harbor Inventory Demo",
      "Orion Water Demo"
    ],
    "created_at": "2026-10-15T06:38:52.900579+00:00",
    "updated_at": "2026-10-15T06:44:23.245038+00:00"
  },
  "layout": {
    "column_width": 1361,
    "column_gutter": 113,
    "column_width_cm": 36.0,
    "column_gutter_cm": 3.0,
    "padding_x": 80,
    "project_columns": 2,
    "unknown_context_column": 0
  },
  "projects": [
    {
      "id": "proj_154a8ec4",
      "name": "Harbor Inventory Demo",
      "state_version": 4,
      "diagram_version": 4,
      "atlas_slot": 1,
      "memory": {
        "knowledge": 9,
        "requirements": 2,
        "decisions": 0,
        "architecture": 0,
        "constraints": 1,
        "assumptions": 0,
        "open_questions": 0,
        "updated_at": "2026-10-15T06:43:17.734366+00:00"
      }
    },
    {
      "id": "proj_d3908082",
      "name": "Orion Water Demo",
      "state_version": 1,
      "diagram_version": 1,
      "atlas_slot": 2,
      "memory": {
        "knowledge": 0,
        "requirements": 0,
        "decisions": 0,
        "architecture": 0,
        "constraints": 0,
        "assumptions": 0,
        "open_questions": 0,
        "updated_at": "2026-10-15T06:19:33.939721+00:00"
      }
    }
  ],
  "unknown_context": {
    "pending": 0
  },
  "revision": {
    "number": 8,
    "updated_at": "2026-10-15T06:44:22.889913+00:00"
  }
}
```

### GET /projects

```json
[
  {
    "id": "proj_d3908082",
    "workspace_id": "ws_default",
    "name": "Orion Water Demo",
    "description": "Separate sample context for village water tank sensors, pump scheduling, and water level alerts.",
    "project_agent_id": "pagent_454aa2c690aa",
    "current_state_version": 1,
    "created_at": "2026-10-15T06:19:32.344920Z",
    "updated_at": "2026-10-15T06:19:32.344926Z"
  },
  {
    "id": "proj_154a8ec4",
    "workspace_id": "ws_default",
    "name": "Harbor Inventory Demo",
    "description": "Sample project: warehouse inventory, stock movements, supplier intake, and low-stock alerts.",
    "project_agent_id": "pagent_13feedd69e8b",
    "current_state_version": 1,
    "created_at": "2026-10-15T06:13:44.506435Z",
    "updated_at": "2026-10-15T06:13:44.506442Z"
  }
]
```
