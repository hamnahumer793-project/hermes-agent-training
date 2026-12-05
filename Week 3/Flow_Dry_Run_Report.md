# Flow Dry-Run Report – Week 3 Education Project

**Project folder:** `C:\Users\Missj\OneDrive\Desktop\Week3_Education_Project`
**Report date:** 2026-12-01
**Mode:** DRY-RUN ONLY — no submission, no generation, no spend, no changes.

---

## 0. Scope & guardrails

This report is a **read-only, dry-run investigation**. It does **not** submit anything to Google Flow, does **not** generate a video, does **not** spend credits, and does **not** purchase anything. The dry run itself changed no project files. This documentation update has since changed report files only; no seven corrected files were modified.

Files inspected:
1. `JSON_V1_Week3.json`
2. `Additional_Scenarios_V1.json`
3. `Amina_Clip_Prompts.md`
4. `Additional_Scenario_Prompts.md`
5. `Validation Report.md`
6. `Validation Report - Additional Scenarios.md`

---

## 1. Available Google Flow-related tools / integrations in the installed Hermes environment

**Finding: there is currently NO supported Google Flow (video-generation) integration in the installed Hermes environment.**

What *is* present:
- **Google Drive (read-only) integration.** The `google-workspace` skill authenticates Google Drive via Google's `google_auth_oauthlib.flow.Flow` with scope
  `https://www.googleapis.com/auth/drive.readonly`.
- **Configurable Gemini / Vertex AI provider identifiers** exist inside the agent runtime (`agent_init.py`, `auxiliary_client.py`, `credential_source.py`), e.g. `"google-gemini"`, `"google-ai-studio"`, `"vertex"`. These are *configurable* provider names, not a pre-installed Flow video tool.
- **Google API client (`google-api-python-client`)** is installed and its discovery docs cover backend services: `dataflow`, `dialogflow`, `workflows`, `workflowexecutions`. None of these is the Flow (Veo) video-generation API.

What is **not** present:
- No active Google Flow / Gemini / Vertex / Veo configuration.
- No Google Flow connection in `gateway-connections.json` (only a `"local"` connection).
- No flow video-generation tool, prompt builder, or clip-retrieval tool.

### Evidence
- `config.yaml` — **no active (non-commented) line** references `google`, `flow`, `vertex`, `veo`, `gemini`, `ai.studio`, or `generativelanguage`.
- `.env` — only **commented-out** placeholders remain:
  - `# GOOGLE_API_KEY=...` (Google AI Studio)
  - `# GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai`
- `google_client_secret.json` — a Google **"installed"** OAuth client for project `cp1-french-reader`.
- `google_token.json` — token scopes: **[drive.readonly] only**. The linked Google account is authenticated for **Drive only**, not for Gemini/Vertex/Flow video.
- `googleapiclient` discovery docs in the environment cover `dataflow`, `dialogflow`, `workflows`, `workflowexecutions` (backend Cloud services) — **no** `generativelanguage` / `video` / `aiplatform` discovery documents for the Flow video API.
- `gateway-connections.json` — `connections: [{ "id": "local", ... }]`; no Flow connection.

### Conclusion
Hermes can be *configured later* to use Google Gemini / Vertex AI for text generation, but it currently has **no supported tool to open Flow, prepare/submit a Flow prompt, or retrieve a generated clip**. Any Flow integration would require first provisioning Google-side credentials and enabling the video-generation API.

---

## 2. Can Hermes open Flow, prepare a prompt, submit a prompt, and retrieve a generated clip?

**No — none of these are currently available:**

| Action | Status |
|---|---|
| Open Flow (console / browser) | ❌ No Flow tool/integration in the installed environment |
| Prepare a Flow prompt | ❌ No Flow prompt-builder tool |
| Submit a Flow prompt | ❌ No Flow submission/generation tool |
| Retrieve a generated clip | ❌ No Flow clip-retrieval tool (no clip-ID resolution) |

**Workflow barrier:** before any of these could work, Google-side setup is required:
1. A Google Cloud project with the **video-generation (Flow/Veo) API enabled**.
2. A Google Cloud **OAuth client** with the correct scopes (for Flow video, not just Drive).
3. An authorised Google account/credentials for that project.
4. Hermes configured with the Flow / Gemini / Vertex provider + base URL + API key/OAuth.

None of these is in place, and none is installed or enabled by default.

---

## 3. Actions that require manual interaction or user approval

- **Google account sign-in / OAuth consent screen** — the Drive OAuth is an OAuth 2.0 flow requiring the user to authorise the app in a browser and (in this environment) copy a verification code manually.
- **Google Cloud project setup** — enabling the video-generation API and registering an OAuth client is a manual Google Cloud admin task.
- **Approval before any paid generation** — the project's own records (`Validation Report - Additional Scenarios.md`, "Next Actions") state: *"Obtain approval before using paid generation"* and *"Demonstrate a dry run and obtain approval before any paid generation."*
- **Post-generation human review** — generated clips must be reviewed before assembly/export (`quality_control` already requires human review on failure).

**Note on the Telegram approval flow:** the project's preferred style is a Telegram APPROVE/REJECT two-button flow. As of this report, **no Telegram relay is configured** (no bot token / chat ID anywhere; `bot_relay/` is empty; `channel_directory.json` platforms is `{}`). So no automated Telegram approval exists yet.

---

## 4. Sample submission plan — CLIP_003 (counting from 1 to 5)

**Goal:** produce the `SCENE_003 / CLIP_003` clip (count 1–5 in French) via Google Flow in DRY-RUN only.

**Planned steps (dry run only — none executed):**

1. **Resolve unresolved IDs** — obtain Amina's Flow character entity ID and Flow voice IDs (see Section 7). These block a valid Flow submission.
2. **Confirm camera framing** for the new clips against the reference (none was separately confirmed in `Amina_Clip_Prompts.md`).
3. **Construct the structured submission payload** from `JSON_V1_Week3.json` fields, `Additional_Scenarios_V1.json` (SCENE_003/CLIP_003), and `Amina_Clip_Prompts.md` (Section 7).
4. **Submit to Flow** — only after approval gates in Section 6 pass.
5. **Monitor the generation** and retrieve the resulting clip (if a retrieval tool were available).
6. **QA review** of the generated clip before any assembly/export.

Each step above is marked pending approval or manual input.

---

## 5. Exact prompt and settings that would be submitted

**Settings (from `JSON_V1_Week3.json` / `generation_settings`):**

| Setting | Value |
|---|---|
| `provider` | `Google Flow` |
| `video_model` | `Veo 3.1 Lite` |
| `aspect_ratio` | `16:9` |
| `default_duration_seconds` | `8` |
| `output_count` | `1` |
| `target_resolution` | `1080p` |
| `visual_style` | `3D educational cartoon` |

**Scene (from `Additional_Scenarios_V1.json` → `SCENE_003`):**

- `id`: `SCENE_003`
- `title`: `Comptons de 1 à 5` (Counting from 1 to 5)
- `location_id`: `LOC_001` (Classroom)

**Clip (from `Additional_Scenarios_V1.json` → `CLIP_003`):**

- `id`: `CLIP_003`
- `order`: `1`
- `duration_seconds`: `8`
- `character_ids`: [`CHAR_001`]
- `action`: *"Amina (student helper) stands beside the board. Five colourful objects appear one by one, each labelled with its number and French word as Amina encourages the children to count along."*
- `dialogue`: `{ "character_id": "CHAR_001", "language": "fr-FR", "text": "Bonjour les enfants ! Comptons ensemble : un, deux, trois, quatre, cinq !" }`
- Camera: `[{"shot": "medium shot", "movement": "slow zoom in"}]`
- `on_screen_text`: `"1 – 2 – 3 – 4 – 5"`
- `audio`: `{ "lip_sync": true, "subtitles": false, "additional_dialogue": false }`

**Stream-prompt text (what would be submitted to Flow):**

> 3D educational cartoon, 16:9, 1080p, 8 seconds.
> Amina (student helper) stands beside a bright colourful kindergarten board. Five colourful objects appear one by one, each labelled with its number and French word, as Amina encourages the children to count along.
> French dialogue (fr-FR): "Bonjour les enfants ! Comptons ensemble : un, deux, trois, quatre, cinq !"
> On-screen text: 1 – 2 – 3 – 4 – 5
> Lip-sync enabled; no additional dialogue.

> Character identity: Amina (young African girl, braids with colourful beads, yellow dress) — appearance to be confirmed against the registered Flow character.

---

## 6. Missing character / voice IDs and other unresolved information

The following **must be resolved before any Flow submission**:

| Item | Current value | Status |
|---|---|---|
| Amina (`CHAR_001`) Flow character entity ID (`flow_entity_id`) | `null` | **Pending** — must be taken from the Flow console |
| Amina (`CHAR_001`) French voice Flow ID (`voices.fr-FR.flow_voice_id`) | `null` | **Pending** — must be taken from Flow voice list |
| Amina (`CHAR_001`) English voice Flow ID (`voices.en-US.flow_voice_id`) | `null` | **Pending** — status `not_created` |
| Amina's `flow_entity_name` | `"Amina"` | set, but no matching `flow_entity_id` |
| Camera framing for new clips | Set in JSON (`medium shot` / `slow zoom in`) | Confirm against reference before generation; no missing setting |

Per `Amina_Clip_Prompts.md` (§141): *"These details must be confirmed before generation. No IDs or missing settings have been invented."* — no id is invented here.

---

## 7. Approval step required before any paid generation

Before the Flow (Veo) call is constructed or submitted, **both** of the following must hold:

1. **Project-level approval (Hermes side).** The user must explicitly APPROVE the dry-run submission. The project records already require this before paid generation. The Telegram approval channel is live with an APPROVE/REJECT test message, but the callback → decision-handling path is **NOT VERIFIED**; until a real press is confirmed, treat approval as manual / documented-in-report.
2. **Google-side approvals.**
   - Google OAuth consent authorisation (sign-in + app access approval).
   - Google Cloud project must have the **video-generation API enabled**.
   - The Google account must hold credentials scoped for the video-generation API (the current Drive-readonly token is **not sufficient** for Flow video generation).

**Only after both approvals pass** may the payload in Section 5 be submitted. No credits are committed during the dry run.

---

## 8. Summary

- **Google Flow integration:** NOT available in the installed Hermes environment. Only Google Drive (read-only) is configured.
- **Hermes can open/submit/retrieve from Flow:** NO. No such tool exists yet.
- **Manual/approval steps:** Google OAuth consent, Google Cloud API enablement, project approval before paid generation, post-generation human review.
- **CLIP_003 submission payload:** ready to present (see Section 5), but blocked on unresolved Flow character/voice IDs.
- **Dry run status:** ✅ COMPLETED — no submission, no generation, no spend. This documentation update changed report files only; no seven corrected files were modified.
