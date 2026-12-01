# Flow Character & Voice ID Audit

**Project:** NAN Education – CP1 French Letter A (Week 3)
**Report date:** Tuesday, 1 December 2026
**Scope:** Determine, via existing project JSON and installed (unauthorized) Hermes tooling, whether Amina's Google Flow character ID and French voice ID can be retrieved through an already configured, authorized integration.
**Status:** **No Flow character/voice ID can be retrieved.** No IDs were invented, no voice was created, no JSON was changed, and no external API call was made.

---

## 1. Summary

- **CHAR_001 (`flow_entity_id`)** is `null` in both JSON files. The JSON records `flow_entity_name: "Amina"` and `reuse_registered_entity: true`, but contains **no actual Flow entity ID**.
- **French voice `amina fr` (`flow_voice_id`)** is `null` in both JSON files. Only the base-voice reference (`Achernar`) is recorded.
- **English voice `Amina_EN`** has `flow_voice_id: null` and `"status": "not_created"`.
- **No configured, authorized Google Flow integration exists** in the installed Hermes environment. The only active Google integration is a read-only Google Drive OAuth credential set (`scope: https://www.googleapis.com/auth/drive.readonly`). There is no Google Flow / generative-video / Vertex AI scope and no Flow client module installed.

**Conclusion:** Amina's Flow character ID and French voice ID **cannot be retrieved through an already configured, authorized integration** in this environment. These values must be obtained directly from Google (Google AI / Vertex AI console or the Google Flow portal) and recorded in the project JSON.

---

## 2. Source data read (existing project JSON)

### 2.1 `JSON_V1_Week3.json` (and mirrored in `Additional_Scenarios_V1.json`)

**Character `CHAR_001` as recorded:**

```json
"characters": [
  {
    "id": "CHAR_001",
    "name": "Amina",
    "flow_entity_id": null,
    "flow_entity_name": "Amina",
    "age": 7,
    "appearance": {
      "description": "Young African girl",
      "hair": "Braids with colorful beads",
      "clothing": "Yellow dress"
    },
    "reference_image": null,
    "voices": {
      "fr-FR": {
        "name": "amina fr",
        "base_voice": "Achernar",
        "flow_voice_id": null,
        "style": "Young, cheerful, clear and educational"
      },
      "en-US": {
        "name": "Amina_EN",
        "flow_voice_id": null,
        "status": "not_created"
      }
    },
    "reuse_registered_entity": true
  }
]
```

### 2.2 `Additional_Scenarios_V1.json`

Identical character block for `CHAR_001`. Same `flow_entity_id: null`, same `flow_voice_id: null` values, same `Amina_EN` `not_created` status. No new character or voice entries were added.

---

## 3. Findings per entity (exact values from JSON)

| Entity | ID | Flow field recorded | Value in JSON | Verdict |
|---|---|---|---|---|
| Character `CHAR_001` (Amina) | `CHAR_001` | `flow_entity_id` | **`null`** | ⚠️ **Unresolved — not retrieved** |
| Character `CHAR_001` (Amina) | `CHAR_001` | `flow_entity_name` | `"Amina"` | Named only; no ID |
| French voice `amina fr` (fr-FR) | `amina fr` | `flow_voice_id` | **`null`** | ⚠️ **Unresolved — not retrieved** |
| French voice `amina fr` (fr-FR) | `amina fr` | `base_voice` | `"Achernar"` | Referenced base voice only; no Flow ID |
| English voice `Amina_EN` (en-US) | `Amina_EN` | `flow_voice_id` | **`null`** | ⚠️ Unresolved |
| English voice `Amina_EN` (en-US) | `Amina_EN` | `status` | `"not_created"` | Not yet created |

**Breakdown:**
1. `CHAR_001` and its `flow_entity_id` — **cannot be retrieved** because the field is `null` in JSON; no Flow entity ID exists in the source data.
2. French voice `amina fr` and its `flow_voice_id` — **cannot be retrieved** because the field is `null`; only a base-voice name (`Achernar`) and a style are recorded.
3. English voice `Amina_EN` — `flow_voice_id` is `null` and `status` is `"not_created"`. No creation has occurred.

---

## 4. Installed Hermes tools — Google Flow integration audit

### 4.1 What is actually installed / available

- **Active integration:** Google Drive OAuth only. Credential files:
  - `google_client_secret.json` → client `683461247857` (project `cp1-french-reader`), `redirect_uris: ["http://localhost"]` (no port).
  - `google_token.json` → authorized_user token, scope **`https://www.googleapis.com/auth/drive.readonly`** only.
- **Google Drive OAuth scopes:** read-only. **No Flow, generative-video, Vertex AI, or geminimi API scope** is present.
- The token in `google_token.json` is authorized **only for Google Drive** read access.

### 4.2 Discovery-cache JSON files found (not installed modules)

A `googleapiclient` discovery-cache directory under Hermes's `uv` archive contains these discovery documents:

| Discovered document | Service |
|---|---|
| `dataflow.v1b3.json` | Google Cloud **Dataflow** (batch processing) |
| `dialogflow.v2`, `dialogflow.v2beta1`, `dialogflow.v3`, `dialogflow.v3beta1.json` | Google Cloud **Dialogflow** |
| `workflowexecutions.v1`, `workflowexecutions.v1beta.json` | Google Cloud **Workflows** |
| `workflows.v1`, `workflows.v1beta.json` | Google Cloud **Workflows** |

These are **discovery-cache JSON files**, not an installed Flow client. They document Cloud Dataflow/Dialogflow/Cloud Workflows APIs, **not** Google Flow video generation (Veo).

### 4.3 What is NOT installed / not authorized

- `googleapiclient` (and `googleapiclient.discovery`) is **NOT installed** (`ModuleNotFoundError`). The discovery JSON files are cached bundles, not importable modules.
- **`google-generativeai` / `vertexai` / Gemini client** — **not installed**.
- **`google-cloud-aiplatform`** (Vertex AI) — **not installed**.
- A Google **Flow** (Veo video generation) API integration — **no such client or scope exists**.
- Google Flow (video-generation) is **not** the same as the Google Cloud **Dataflow**/Workflows items present.

### 4.4 Authorized scopes vs. required scope for Flow

| Item | Scopes present | Flow-relevant scope present? |
|---|---|---|
| `google_token.json` | `drive.readonly` | ❌ **No** |
| `google_client_secret.json` | no scopes declared | ❌ No |

---

## 5. Can a supported Google Flow integration retrieve these IDs?

**No.**

Justification:
- The only Google integration that is **authorized/configured** in this environment is Google Drive OAuth, and its scope is **`drive.readonly`**. It cannot retrieve Flow entity or voice IDs.
- No Google Flow / Gemini / Vertex AI integration is **installed, configured, or authorized**. The `googleapiclient` module is not installed, and the discovery-cache JSON files visible in the environment are cached bundles for unrelated Google Cloud services (Dataflow, Dialogflow, Workflows), not a Flow (Veo) integration.
- Therefore no supported, already-authorized integration can retrieve `CHAR_001`'s Flow entity ID or `amina fr`'s Flow voice ID.

---

## 6. Blockers to retrieving these IDs

| Blocker | Detail |
|---|---|
| No Flow entity/voice ID in JSON | `flow_entity_id` and `flow_voice_id` are `null` in the source data |
| No Flow integration configured | Only Google Drive (read-only) OAuth is authorized |
| No Flow client installed | `googleapiclient` and any generative-video client are absent |
| No GenAI scope granted | Token scope is `drive.readonly` only |
| English voice not created | `Amina_EN` marked `status: "not_created"` |

---

## 7. What the user must do (manual, out-of-band)

1. Obtain the **Flow entity ID** for `CHAR_001` from the Google Flow / Google AI platform console and add it to JSON as `flow_entity_id` (a real ID, not a placeholder).
2. Obtain the **Flow voice ID** for `amina fr` (fr-FR) from the Google Voice/generative media console and add it to JSON as `flow_voice_id`.
3. (If needed) create and obtain the Flow voice ID for `Amina_EN`, and set `status` from `not_created` to `created` plus the real ID.
4. Regenerate/restage the Google OAuth credential with the appropriate Flow/generative AI scope if a Flow integration is subsequently authorized (currently scope is `drive.readonly` only).

**No such values exist in the current source data, and none has been invented here.**

---

## 8. Audit result (summary)

| Check | Result |
|---|---|
| `CHAR_001` `flow_entity_id` retrievable via configured integration | ❌ **No** — field is `null` in JSON; no Flow integration authorized |
| `amina fr` `flow_voice_id` retrievable | ❌ **No** — field is `null`; no Flow voice authorized |
| `Amina_EN` creation status | ⚠️ `not_created` — no ID exists |
| Supported/authorized Google Flow integration present | ❌ **No** — only Google Drive read-only OAuth present |
| External API calls made | ❌ None |

**Overall:** Amina's Flow character ID and French voice ID **cannot be retrieved through an already configured, authorized integration**. They must be supplied manually and recorded in the project JSON.

---

_By: Hermes Agent | Week 3 Education Project | Flow Character/Voice ID audit (no IDs invented, no API calls made)_
