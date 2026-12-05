# Week 3 Prompt Consistency Report

**Prepared for:** Boss / Project Stakeholder
**Date:** Tuesday, 1 December 2026
**Project folder:** `C:\Users\Missj\OneDrive\Desktop\Week3_Education_Project`
**Scope:** Consistency audit of four clip prompts across four source files:
- `JSON_V1_Week3.json` (original 2-clip template)
- `Additional_Scenarios_V1.json` (extended 4-clip JSON)
- `Amina_Clip_Prompts.md` (Amina clip prompts)
- `Additional_Scenario_Prompts.md` (counting + shapes scenario prompts)

**Note on file scope:** `JSON_V1_Week3.json` is the original 2-clip template. `Additional_Scenarios_V1.json` extends it to 4 clips. The "four clips" audited below are `CLIP_001`, `CLIP_002`, `CLIP_003`, and `CLIP_004`.

**Status:** Read-only consistency audit, updated 6 December 2026 after the approved seven-file correction. The original audit made no edits; after that correction the JSON/prompt files were updated and their approved SHA-256 hashes were rechecked. This document reflects the corrected files.

---

## 1. Duration check — 8 seconds for every clip

| Clip | JSON source | Duration | Amina / Additional prompt file | Duration | Verdict |
|---|---|---|---|---|---|
| CLIP_001 | `JSON_V1_Week3.json` / `Additional_Scenarios_V1.json` | 8 s | `Amina_Clip_Prompts.md` + `Additional_Scenario_Prompts.md` | 8 s | ✅ PASS |
| CLIP_002 | `JSON_V1_Week3.json` / `Additional_Scenarios_V1.json` | 8 s | `Amina_Clip_Prompts.md` | 8 s | ✅ PASS |
| CLIP_003 | `Additional_Scenarios_V1.json` | 8 s | `Additional_Scenario_Prompts.md` | 8 s | ✅ PASS |
| CLIP_004 | `Additional_Scenarios_V1.json` | 8 s | `Additional_Scenario_Prompts.md` | 8 s | ✅ PASS |

All four clips are **8 seconds** in the JSON, the Amina prompt file, and the additional scenario prompt file. PASS.

---

## 2. Amina consistency across her two clips (CLIP_001 and CLIP_002)

**Verified across `Amina_Clip_Prompts.md` and both JSON files:**

| Attribute | CLIP_001 | CLIP_002 | Verdict |
|---|---|---|---|
| Character | `CHAR_001` (Amina) | `CHAR_001` (Amina) | ✅ Consistent |
| Character description | Young African girl, braided hair, colourful beads, yellow dress | Use the same Amina character from Clip 1 | ✅ Consistent |
| Location | `LOC_001` | `LOC_001` | ✅ Consistent |
| Classroom | Bright Ivorian classroom, green chalkboard, wooden furniture | Same bright Ivorian classroom | ✅ Consistent |
| Voice / language | `fr-FR` | `fr-FR` | ✅ Consistent |

**Verdict: PASS.** Amina's appearance, clothing, hair, and classroom are consistent across CLIP_001 and CLIP_002.

*Note:* Character nominal age in JSON is `7` while the target audience is `4–6`. This is not a consistency error (the character is the teacher/helper, older than the students); flagged here only for completeness.

---

## 3. French dialogue preserved exactly as written in the JSON

| Clip | JSON V1 / Additional JSON dialogue | Corresponding prompt file dialogue | Match |
|---|---|---|---|
| CLIP_001 | "Bonjour les amis ! Aujourd'hui, nous allons apprendre la lettre A." | "Bonjour les amis ! Aujourd'hui, nous allons apprendre la lettre A." (`Amina_Clip_Prompts.md`) | ✅ Exact |
| CLIP_002 | "Regardez l'avion. Avion commence par A." | "Regardez l'avion. Avion commence par A." (`Amina_Clip_Prompts.md`) | ✅ Exact |
| CLIP_003 | "Bonjour les enfants ! Comptons ensemble : un, deux, trois, quatre, cinq !" | "Bonjour les enfants ! Comptons ensemble : un, deux, trois, quatre, cinq !" (`Additional_Scenario_Prompts.md`) | ✅ Exact |
| CLIP_004 | "Découvrons les formes ! Voici un cercle, un triangle et un carré !" | "Découvrons les formes ! Voici un cercle, un triangle et un carré !" (`Additional_Scenario_Prompts.md`) | ✅ Exact |

**Verdict: PASS.** French dialogue is preserved exactly as written in the JSON for all four clips.

---

## 4. Counting and shapes scenarios — age-appropriate French and correct educational content

### Clip 003 — Counting 1–5
- **Dialogue (French):** "Bonjour les enfants ! Comptons ensemble : un, deux, trois, quatre, cinq !"
- **Educational content:** Counts 1 to 5 in French; numbers appear in the correct order (1–2–3–4–5).
- **On-screen text:** `1 – 2 – 3 – 4 – 5` (matches the counting order).
- **Audience fit:** Age-appropriate for CP1 / 4–6 years.
- ✅ Verdict: **Correct and age-appropriate.**

### Clip 004 — Shapes
- **Dialogue (French):** "Découvrons les formes ! Voici un cercle, un triangle et un carré !"
- **Educational content:** Introduces three basic geometric shapes in French. On-screen text: `CERCLE – TRIANGLE – CARRÉ`.
- **Namespace check:** shapes are cercle, triangle, carré — correct French names for circle, triangle, square.
- **Audience fit:** Age-appropriate for CP1 / 4–6 years.
- ✅ Verdict: **Correct and age-appropriate.**

### Minor non-blocker (not a dialogue difference)
- `Additional_Scenario_Prompts.md` adds the indefinite article ("un cercle", "un triangle", "un carré") in the **action/visual description** for Scenario 2, whereas the JSON action lists the shapes as "cercle, triangle, carré" without articles. This is a visual-action wording difference only — it does **not** affect the dialogue, which matches exactly. Approved as a non-blocking minor wording note.

---

## 4. French and English voice instructions — not mixed

| Voice field (JSON) | Language | Status |
|---|---|---|
| `amina fr` / `base_voice: Achernar` | fr-FR | Active educational voice for all clips |
| `Amina_EN` / `status: not_created` | en-US | Not created; never referenced in any prompt |

**Voice/character consistency:**

| File | Language used | English voice included? |
|---|---|---|
| `JSON_V1_Week3.json` | fr-FR (active) | No (en-US marked not_created) |
| `Additional_Scenarios_V1.json` | fr-FR (active) | No (en-US marked not_created) |
| `Amina_Clip_Prompts.md` | fr-FR | No |
| `Additional_Scenario_Prompts.md` | fr-FR | No |

**Verdict: PASS.** Every file and every clip uses **French (fr-FR)** as the voice/language instruction. English is confined to a separate, `not_created` voice record (`Amina_EN`) and is never mixed into a French prompt. French and English voice instructions are not mixed.

---

## 5. Missing camera details, character IDs, and voice IDs — flagged, not invented

| Item | Status | How it is handled |
|---|---|---|
| **Camera — CLIP_002** | ✅ Specified | `Amina_Clip_Prompts.md` and `JSON_V1_Week3.json` use `medium shot` / `slow zoom in`; no camera is missing or invented. |
| Camera — CLIP_001, CLIP_003, CLIP_004 | ✅ Specified | `medium shot`, `slow zoom in` present in both JSON and prompt files. |
| **Character ID — all clips** | ✅ Present | All four clips use `CHAR_001` (Amina). No character ID is missing. |
| **Character/film flow entity ID** | ⚠️ **Unresolved** | `flow_entity_id` is `null` for `CHAR_001`. Flagged as a warning by the validation script; not invented. |
| **French voice ID** | ⚠️ **Unresolved** | `flow_voice_id` is `null` for `amina fr` (fr-FR). Flagged as a warning; no voice ID invented. |
| **English voice** | ⚠️ `not_created` | `Amina_EN` marked `not_created`; not used in any prompt. |

**Verdict: PASS.** Missing/internal IDs are either present (`CHAR_001` for all clips) or clearly flagged as unresolved (`flow_entity_id`, `flow_voice_id`), and no values are invented. The previously missing camera field for CLIP_002 has been set (`medium shot` / `slow zoom in`); no camera is missing.

---

## 6. Consolidated results

| Check | Result | Notes |
|---|---|---|
| 1. All clips 8 seconds | ✅ PASS | JSON + prompt files agree |
| 2. Amina consistency (CLIP_001 ↔ CLIP_002) | ✅ PASS | Character, clothing, hair, classroom consistent |
| 3. French dialogue matches JSON | ✅ PASS | Exact character-for-character |
| 4. Counting/shapes age-appropriate & correct | ✅ PASS | Minor non-blocking action-text wording note only |
| 5. French/English voices not mixed | ✅ PASS | en-US voice not_created; never used |
| 6. Missing IDs flagged, none invented | ✅ PASS | Camera for CLIP_002 is set; Flow IDs flagged as null. The seven-file correction set the camera and applied the CLIP_003/004 Amina/CHAR_001 consistency. |

**Overall:** **CONSISTENT.** No blocking discrepancies found between the JSON files and the prompt documents.

---

## 7. Outstanding items (for completeness)

These are informational, not blocking consistency issues:

- **CLIP_003 / CLIP_004 geometry wording:** the shapes are recorded as `cercle, triangle, carré` in the JSON, but validation of the extended JSON relies on the correct order and correct shape names (which match). No change needed.
- **Flow character entity ID and French voice ID** remain unresolved (`null`). These must be confirmed before any generation.
- **Camera for CLIP_002** is now specified (`medium shot` / `slow zoom in`) in the JSON and prompts; confirm against the reference before generation.

---

## 8. Files reviewed and validation results

| File | Validation run | Result |
|---|---|---|
| `JSON_V1_Week3.json` | `python3 validate_json_v1.py` | PASS (2 scenes, 2 clips) |
| `Additional_Scenarios_V1.json` | `python3 validate_additional_scenarios.py` | PASS (4 scenes, 4 clips) |

Both JSON files pass validation; the only outputs were warnings about unresolved Flow character/voice IDs, which are documented above.

---

_By: Hermes Agent | Week 3 Education Project | Prompt consistency audit (read-only)_
