# Hermes → Google Flow Workflow Plan

**Project:** NAN Education – CP1 French Letter A (Week 3)
**Document type:** Proposed workflow specification (draft for review)
**Status:** Draft plan – NOT executed. No prompt has been submitted to Google Flow. No media generated, no credits spent.

---

## 1. Purpose and Scope

This document specifies the proposed end-to-end workflow for converting a structured scenario (JSON) into a video clip via Google Flow, and for recording and quality-checking the result.

It covers the steps from reading the JSON scenario through to human quality review of the generated clip.

**Important:** This is a **proposed workflow plan only**. It does **not** imply that the Google Flow integration has been verified as working in this environment. Verified capabilities are clearly marked as such; unverified steps are marked as **proposed / to verify**.

---

## 2. Current State (verified in this project)

### 2.1 Files present
| File | Role |
|---|---|
| `JSON_V1_Week3.json` | Original JSON V1 scenario template |
| `Additional_Scenarios_V1.json` | Extended JSON with 2 additional scenarios (counting + shapes) |
| `Amina_Clip_Prompts.md` | Draft clip prompts derived from JSON V1 |
| `Additional_Scenario_Prompts.md` | Draft scenario prompts for the 2 additional scenarios |
| `validate_json_v1.py` | JSON structure validation script |
| `Reference Review.md` | Reference video review |
| `Reference_Video_Inspection_Report.md` | Frame-by-frame reference video inspection |

### 2.2 Structured scenario data (from JSON files)
| Entity | ID | Flow-ready field |
|---|---|---|
| Character | `CHAR_001` (Amina) | `flow_entity_id: null` (unresolved) |
| Character voice (fr-FR) | `amina fr` / base `Achernar` | `flow_voice_id: null` (unresolved) |
| Character voice (en-US) | `Amina_EN` | `flow_voice_id: null` – status `not_created` |
| Location | `LOC_001` (Classroom) | no Flow ID field present |
| Scenes/clips | `SCENE_001..004` / `CLIP_001..004` | no Flow ID field present |

### 2.3 Generation settings (from JSON `generation_settings`)
- Provider: **Google Flow**
- Video model: **Veo 3.1 Lite**
- Aspect ratio: **16:9**
- Default duration: **8 seconds**
- Output count: **1**
- Target resolution: **1080p**
- Visual style: **3D educational cartoon**

### 2.4 Resolved and unresolved identifiers
**Resolved (present in JSON):**
- Character ID: `CHAR_001`
- Location ID: `LOC_001`
- Scene IDs: `SCENE_001` … `SCENE_004`
- Clip IDs: `CLIP_001` … `CLIP_004`
- Project ID: `NAN_EDUCATION`

**Unresolved (null / missing and must not be invented):**
- Google Flow character entity ID (`flow_entity_id: null`)
- Google Flow French voice ID (`flow_voice_id: null`)
- Google Flow English voice ID (`flow_voice_id: null`, status `not_created`)

### 2.5 Known limitations
- **Telegram approval is NOT configured.** No bot token, chat ID, or relay wiring exists in this environment. No Telegram APPROVE/REJECT flow is available; approval must be handled out-of-band (e.g., chat with the user directly).
- **Google Flow integration has not been verified.** The existence of a working Hermes → Google Flow connection is a **proposed/unknown** capability. No API calls, credentials, or configuration have been made.
- **Speech-to-text is not available.** Dialogue and voice details in reference clips remain unverified.
- **Camera settings for Clip 2 are not specified** in JSON V1 (`Amina_Clip_Prompts.md` flags this).

---

## 3. Workflow Overview (8 steps)

The workflow is written as a sequence of numbered steps. Each step follows the same pattern:

1. **Purpose** – what this step does.
2. **Relationship to previous step** – transition.
3. **Specified actions** – the sequence of actions.
4. **Input / output** – what enters and leaves the step.
5. **Status** – `implemented` or `proposed`.

> **Status legend:**
> - `implemented` = an action is already done in this project (verified by inspection).
> - `proposed` = the action is a planned step that is not yet verified as working.
> - `to verify` = the step may require future verification before use.

---

### Step 1 – Read and retrieve a scenario from the JSON file

**Purpose:** Load the structured scenario (JSON) so that the correct scene, clip, character, and location data can be selected downstream. This step must be read-only with respect to source files.

**Relationship to previous step:** This is the entry point of the workflow. No generation may begin before the scenario has been retrieved and parsed.

**Specified actions:**
1. Locate the scenario file (`JSON_V1_Week3.json` or `Additional_Scenarios_V1.json`) in the project folder.
2. Parse the JSON into an in-memory data structure (object / dictionary).
3. Verify that all required top-level sections exist:
   - `project`
   - `generation_settings`
   - `characters`
   - `locations`
   - `scenes`
   - `quality_control`
   - `post_production`
4. Extract the project fields: id, grade, subject, lesson_id, title, language, audience_age, educational_objective.
5. Extract `generation_settings` (provider, video_model, aspect_ratio, default_duration_seconds, output_count, target_resolution, visual_style).
6. Extract `characters[]`, `locations[]`, and `scenes[]` arrays.
7. For each scene, extract its `clips[]` array and the first clip as the primary scenario clip.

**Input:** The JSON scenario file path (e.g., `JSON_V1_Week3.json`).
**Output:** A parsed scenario record containing project metadata, generation settings, and one or more scene/clip records.

**Status:** `implemented` (JSON reading/parsing is the standard import path for this project; the validation script in this folder demonstrates the parsing contract). The retrieval logic itself is `proposed` as a formal Hermes function.

**Unverified / open items:**
- The exact tooling/API to use for step 1 in Hermes is not yet defined and must be designed and tested before use.

---

### Step 2 – Validate the JSON before preparing a prompt

**Purpose:** Confirm that the retrieved JSON is well-formed and complete before any prompt is generated. This prevents generating from a broken or incomplete scenario.

**Relationship to previous step:** Runs immediately after JSON retrieval and before prompt preparation.

**Specified actions:**
1. **Syntax check:** Confirm the file is valid JSON (parse without `JSONDecodeError`).
2. **Required sections check:** Confirm the presence of all required top-level sections listed in Step 1.4.
3. **Required project fields check:** Confirm the presence of project fields: id, grade, subject, lesson_id, title, language.
4. **Identity uniqueness check:**
   - Character IDs unique within `characters[]`.
   - Location IDs unique within `locations[]`.
   - Clip IDs unique within all scenes.
5. **Reference integrity checks:**
   - Every `location_id` in a scene must exist in `locations[]`.
   - Every `character_id` in a clip and its dialogue must exist in `characters[]`.
6. **Duration check:** Every clip `duration_seconds` must equal the generation target (8 s).
7. **Dialogue check:** For each clip, the dialogue record must have a `character_id` present in `characters[]`, a `language` matching the project language, and non-empty `text`.
8. **Unresolved-identifier check:** Report any `flow_entity_id` or `flow_voice_id` that is `null` as a warning (not an error, but a manual review item).
9. **Output result:** PASS (no errors) or FAIL (errors present). Warnings are reported separately.

**Input:** The parsed scenario record from Step 1.
**Output:** A validation report (PASS / FAIL with a list of errors, plus warnings).

**Status:** `implemented` (the companion file `validate_json_v1.py` performs these checks; running it is the established validation step).

**Unverified / open items:**
- Validation should be re-run after any JSON change, including the two additional scenarios (counting/shapes) added to `Additional_Scenarios_V1.json`.

---

### Step 3 – Select the correct character, location, scene and clip IDs

**Purpose:** Identify the exact IDs that must be passed to the generation provider, avoiding mismatch between the JSON scenario and the generation request.

**Relationship to previous step:** Runs after JSON validation passes.

**Specified actions:**
1. From the validated JSON, read:
   - Character ID(s): `characters[].id`
   - Location ID(s): `locations[].id`
   - Scene ID(s) and clip ID(s): `scenes[].id`, `clips[].id`
2. Verify that the selected clip's `character_ids` list contains the correct character ID(s).
3. Verify that the selected clip's `location_id` matches a location ID present in `locations[]`.
4. Select the **source scene** and **target clip** IDs to be generated (e.g., `CLIP_001`, `CLIP_003`, etc.).
5. Capture the generation metadata for the selected clip:
   - `action` (the visual action description)
   - `dialogue.text`, `dialogue.language`
   - `camera.shot`, `camera.movement`
   - `on_screen_text`
   - `audio` settings (lip_sync, subtitles, additional_dialogue)
6. If any referenced ID is missing (e.g., `flow_entity_id` is null), record it as a warning and do not invent a value.

**Input:** Validated scenario record from Step 2.
**Output:** A selected-clip record containing:
- character IDs
- location ID
- scene ID / clip ID
- action, dialogue, camera, on-screen text, audio

**Status:** `implemented` (ID structure is defined in JSON V1; the JSON itself is the source of truth). The explicit selection logic is `proposed`.

**Unverified / open items:**
- `CHAR_001`'s Flow character entity ID is not yet available; selection must not rely on inventing one.
- The French voice ID is not yet available; selection must not rely on inventing one.

---

### Step 4 – Prepare the Google Flow prompt using the existing generation settings

**Purpose:** Build the prompt string and all required parameters for a Google Flow video generation request, based only on data present in the JSON.

**Relationship to previous step:** Runs after character/location/scene/clip selection.

**Specified actions:**
1. Load `generation_settings` from the JSON:
   - provider: `Google Flow`
   - video_model: `Veo 3.1 Lite`
   - aspect_ratio: `16:9`
   - default_duration_seconds: `8`
   - output_count: `1`
   - target_resolution: `1080p`
   - visual_style: `3D educational cartoon`
2. Load the selected clip metadata from Step 3.
3. Build the prompt using only verifiable scenario data:
   - Character description (from `characters[].appearance`)
   - Environment description (from `locations[].description`)
   - Action instruction (from `clips[].action`)
   - Dialogue text (from `clips[].dialogue.text`)
   - On-screen text (from `clips[].on_screen_text`)
   - Camera instruction (from `clips[].camera`)
   - Audio instructions (from `clips[].audio` and `generation_settings.visual_style`)
4. Apply the generation settings:
   - duration → `default_duration_seconds` (8 s)
   - aspect ratio → `16:9`
   - resolution → `target_resolution` (1080p)
   - model → `video_model` (Veo 3.1 Lite)
   - output count → `output_count` (1)
   - visual style → `visual_style`
5. If the JSON contains an explicit `camera` setting, use it; if the camera is not specified, note that it is **unresolved** and flag it for the user rather than inventing a default.
6. Do **not** include any Flow entity/voice ID in the prompt, because those IDs are unresolved (`null`). The generation request must not require a Flow character ID or voice ID that the JSON does not supply.

**Input:** Selected clip metadata (Step 3) + JSON generation settings (Step 1/2).
**Output:** A complete generation prompt + generation parameters object.

**Status:** `proposed` (this is the design for how a prompt would be constructed; the actual Hermes-to-Flow prompt submission has not been verified).

**Unverified / open items:**
- The exact format expected by the Google Flow API is unknown in this environment and must be verified before use.
- Flow character and voice IDs must be confirmed before the prompt can be submitted (they are currently unresolved).

---

### Step 5 – Show the prompt to the user for review

**Purpose:** Present the generated prompt and parameters to the user before any paid generation occurs, so they can approve or reject the content.

**Relationship to previous step:** Runs after Step 4.

**Specified actions:**
1. Display to the user:
   - The full generated prompt text.
   - The generation parameters (provider, model, aspect ratio, duration, resolution, output count, visual style).
   - The selected character, location, scene, and clip IDs.
   - Any unresolved identifiers (e.g., Flow character/voice IDs) that remain `null`.
2. Ask the user to review and **explicitly confirm** approval or rejection.
3. Do **not** proceed to any paid generation until the user provides explicit confirmation.

**Input:** The prompt + parameters from Step 4.
**Output:** User confirmation (APPROVE or REJECT), or abandonment of the request.

**Status:** `implemented` (the workflow requires explicit user confirmation before paid generation; this is a mandatory gate). The prompt content itself is `proposed` until generated.

**Unverified / open items:**
- The method for displaying the prompt to the user and receiving an explicit response in this environment is not yet defined (see Section 7).

---

### Step 6 – Request explicit APPROVE or REJECT confirmation before any paid generation

**Purpose:** Enforce a consent gate before any money is spent on generation.

**Relationship to previous step:** After the user has reviewed and confirmed (Step 5).

**Specified actions:**
1. Wait for the user's explicit response: **APPROVE** or **REJECT**.
2. If **REJECT**: stop the workflow, do not generate, and record the rejection (with the reason, if provided).
3. If **APPROVE**: proceed to Step 7 (generation) — but **only** with the user's explicit APPROVE.
4. Record:
   - Timestamp of approval.
   - The approval payload (prompt ID, parameter set).
   - The fact that approval was given explicitly by the user.

**Input:** User's explicit APPROVE or REJECT decision.
**Output:** Go/no-go decision. If go, proceed to Step 7. If no-go, stop.

**Status:** `implemented` (the workflow requires explicit confirmation before paid generation; this is a mandatory safety gate).

**Important:**
- **Telegram approval is NOT configured.** No bot or relay is wired for APPROVE/REJECT. Any approval must be captured through an available out-of-band channel, not assumed from Telegram.
- No generation may occur before this step.

---

### Step 7 – Record the result and errors

**Purpose:** Persist the generation request and its result (success, failure, or user-rejected) for audit and retry purposes.

**Relationship to previous step:** After the generation attempt.

**Specified actions:**
1. On submission, record a result entry containing:
   - Result type: `success`, `error`, or `rejected`.
   - The prompt/parameters used (for reproduction).
   - The generated clip identifier(s), if any.
   - Errors and warnings returned by the generation request.
   - Summary of review decision (APPROVE/REJECT).
2. If the generation request fails, capture the full error message and status code (or equivalent provider-level error).
3. If the result is `error`, apply the project's quality-control policy:
   - Max attempts per clip: `3` (from `quality_control.max_attempts_per_clip`).
   - Regenerate only the failed clip: `regenerate_failed_clips_only: true`.
   - If a clip fails permanently, require human review before retrying.
4. If the user rejected, do not count it as an attempt; permanently stop that request.

**Input:** The generation result (success/failure/rejection).
**Output:** A results/log record written to a persistent store.

**Status:** `proposed` (the logging/record-keeping mechanism is not yet defined in this environment).

**Unverified / open items:**
- Where and how generation results are persisted (file, database, remote log) must be designed and tested before use.

---

### Step 8 – Retrieve the generated clip and perform human quality checks, if supported

**Purpose:** Obtain the generated clip from the provider and have a human review it against the quality-control checklist.

**Relationship to previous step:** After the generation result is available.

**Specified actions:**
1. Retrieve the generated clip:
   - Locate the clip in the storage destination (Google Drive, per `post_production.storage_provider`).
   - Download/access the clip file.
2. Perform human quality checks (attended, not automated unless a tool is verified):
   - Character consistency (same design as `CHAR_001`).
   - Clothing consistency.
   - Classroom/location consistency.
   - Language and dialogue accuracy (if speech is audible/checkable).
   - Lip-sync.
   - Educational accuracy.
   - On-screen text.
   - Video duration (target 8 s).
   - Visual quality / absence of artifacts.
3. Record the QA outcome:
   - PASS or FAIL for each check.
   - Notes for any FAIL item.
4. If a clip FAILs QA:
   - Retry generation (up to `max_attempts_per_clip`).
   - Regenerate only the failed clip (`regenerate_failed_clips_only: true`).
   - If it cannot pass after retries, escalate for human review (`require_human_review_on_failure: true`).

**Input:** The generated clip file(s).
**Output:** A QA report and the clip's retention/export decision.

**Status:** `proposed` (the clip retrieval and QA tooling has not been verified in this environment).

**Unverified / open items:**
- Google Flow's actual output storage and retrieval path is unknown and unverified.
- No speech-to-text or video-analysis tool is installed, so many QA checks (especially dialogue, voice, and lip-sync) cannot be performed automatically. Human review is required.

---

## 4. Step Relationship Summary

| Step | Purpose | Status |
|---|---|---|
| 1. Read/retrieve scenario | Load and parse the JSON scenario | implemented (parsing contract exists); retrieval function `proposed` |
| 2. Validate JSON | Confirm structure, IDs, duration, dialogue | `implemented` (validate_json_v1.py) |
| 3. Select IDs | Identify character/location/scene/clip IDs | `implemented` (JSON is source of truth); selection logic `proposed` |
| 4. Prepare prompt | Build the generation prompt + parameters | `proposed` |
| 5. Show prompt to user | Present prompt for review | `implemented` (mandatory review gate) |
| 6. APPROVE/REJECT | Consent before paid generation | `implemented` (mandatory safety gate) |
| 7. Record result | Persist request + result + errors | `proposed` |
| 8. Retrieve + QA | Pull clip and human-review quality | `proposed` |

---

## 5. Unresolved and Important Items

| Item | Status | Action |
|---|---|---|
| Google Flow integration availability | **Not verified** | Do not claim it works; treat as `proposed` |
| Google Flow character entity ID (`CHAR_001`) | `null` | Confirm before generation |
| Google Flow French voice ID (`amina fr`) | `null` | Confirm before generation |
| Google Flow English voice ID (`Amina_EN`) | `null`, status `not_created` | Do not use |
| Camera settings for Clip 2 | Not specified in JSON V1 | Confirm before generation |
| Speech-to-text availability | Not available | Dialogue/voice QA requires human |
| Telegram approval | **Not configured** | Do not rely on it for APPROVE/REJECT |
| Result logging | Not implemented | Design and test before use |

---

## 6. Guardrails

- No videos may be generated.
- No credits may be spent.
- No project JSON files may be changed.
- No APIs may be configured, and no credentials requested.
- Telegram approval must not be assumed to be configured.
- All Google Flow claims must be verified before being stated as working.

---

## 7. Pre-approval prompt for the user (Step 5 / Step 6)

> The following scenario is ready for review. Please confirm:
> - **CLIP_001** (Scene `SCENE_001` – Introduction)
> - Character: `CHAR_001` (Amina)
> - Location: `LOC_001` (Classroom)
> - Language: French (fr-FR)
> - Dialogue: "Bonjour les amis ! Aujourd'hui, nous allons apprendre la lettre A."
> - Duration: 8 s | 16:9 | 1080p | Veo 3.1 Lite
> - Flow character/voice IDs: unresolved (`null`) in JSON V1
>
> **Response:** Type **APPROVE** or **REJECT** (no Telegram flow is configured).

---

## 8. Current status and next steps

- ✅ Steps 1–3: supported by existing JSON files and the validation script.
- ✅ Step 5–6: explicit user approval gate is mandatory and currently the only enforced consent path.
- ⚠️ Step 4: prompt generation is designed but not executed/verified.
- ⚠️ Steps 7–8: recording and clip retrieval/QA are unverified (Google Flow integration and output path unknown).

**Suggested first actions:**
1. Use the pre-approval prompt in Section 7 to obtain a user decision.
2. Confirm Flow character/voice IDs before any generation attempt.
3. Only then, if the user approves and IDs are confirmed, attempt an actual generation.
