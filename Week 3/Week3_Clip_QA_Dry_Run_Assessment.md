# Week 3 Clip QA – Dry-Run Assessment

**Project:** NAN Education – CP1 French Letter A (Week 3)
**Assessment date:** Friday, 4 December 2026
**Scope:** Every clip available in the environment at assessment time.
**Mode:** DRY RUN. No clip was generated. No clip was regenerated. No credits were spent.

> **HISTORICAL 4 DECEMBER BASELINE.** This ten-criterion assessment recorded **6 PASS / 3 NOT VERIFIED / 1 minor FAIL per clip**, with duration **7.93 s** recorded as a minor FAIL against an exact 8.00 s target. It predates the 5 December **14-item `Video_QA_Checklist.md`** (**10 PASS / 4 NOT VERIFIED or PENDING**) and the Whisper/human dialogue verification (`Whisper_Investigation_Report.md`). Use those for current status. This report is retained for historical evidence; do not delete it. Duration is **PASS within the agreed ±0.10-second tolerance** in the current checklist, so the old "FAIL (minor)" is not the current result.

---

## 1. What was available

| Clip | Type | Location | Status |
|---|---|---|---|
| Amina reference clip (`Amina_pointing_at_chalkboard_af42fda4 (1).mp4`) | Reference (source) | `C:\Users\Missj\Downloads` | Present |
| Chalk Girl reference clip (`Girl_pointing_at_chalkboard_d23d43fa.mp4`) | Reference (source) | `C:\Users\Missj\Downloads` | Present |
| CLIP_001 – Amina / letter A | **Generated** | — | **Does not exist** |
| CLIP_002 – A / avion | **Generated** | — | **Does not exist** |
| CLIP_003 – Counting 1–5 | **Generated** | — | **Does not exist** |
| CLIP_004 – Shapes | **Generated** | — | **Does not exist** |

A filesystem sweep of the project folder, the user profile and common media locations found **zero generated clips**. The only video files present are the two reference clips above (plus unrelated screen recordings under `Videos\Screen Recordings`, which are not project outputs).

**Therefore this is a dry-run QA assessment of the two reference clips only. Actual video QA of generated clips could not be performed because no generated clips exist.**

---

## 2. Method

- Technical properties verified with `ffprobe` (container, codec, resolution, frame rate, frame count, duration, size).
- Frames extracted at 1 fps and inspected with the image-analysis tool.
- Findings cross-checked against the existing `Reference_Video_Inspection_Report.md` (14 frames analysed across both clips) and `Reference Review.md`.
- Criteria are the ten in `Video_QA_Checklist.md` plus the task's QA list: character appearance and consistency; yellow dress and braided hairstyle; voice consistency; French dialogue and pronunciation; lip synchronization; classroom environment; educational accuracy; displayed text; eight-second duration; visual quality and continuity.

**Evidence rule:** a criterion is marked **PASS** only where it was actually inspected. Where the required evidence does not exist in the environment, the criterion is marked **NOT VERIFIED** — never PASS.

---

## 3. Technical properties (verified)

| Property | Amina reference | Chalk Girl reference | Target |
|---|---|---|---|
| Container / codec | MP4 / H.264 + AAC | MP4 / H.264 + AAC | — |
| Resolution | 1280×720 | 1280×720 | 1080p (target) |
| Frame rate | 24 fps | 24 fps | — |
| Frame count | 190 | 190 | — |
| Duration | **7.93 s** | **7.93 s** | 8 s |
| Size | 1,268,894 B | 2,093,271 B | — |

**Duration finding:** both references are **7.93 s**, i.e. **0.07 s short** of the 8 s target. Recorded as a minor deviation, not a pass.

---

## 4. Clip A – Amina reference (`Amina_pointing_at_chalkboard_af42fda4 (1).mp4`)

| # | Criterion | Result | Evidence / note |
|---|---|---|---|
| 1 | Character appearance and consistency | **PASS** | Young Black girl, ~5–7 yrs, deep brown skin, large brown eyes, stud earring. Consistent across inspected frames. Matches `CHAR_001` description. |
| 2 | Yellow dress and braided hairstyle | **PASS** | Bright yellow short-sleeved dress with subtle pale leaf pattern; black box braids with multicoloured beads (pink/blue/yellow/green/purple/orange). |
| 3 | Voice consistency | **NOT VERIFIED** | No speech-to-text, voice-proxy or audio-analysis tooling installed (see `Reference_Audio_Inspection_Report.md`). |
| 4 | French dialogue and pronunciation | **NOT VERIFIED** | No STT available. Character is mid-speech in several frames, confirming an utterance occurs, but the words and pronunciation cannot be established. |
| 5 | Lip synchronization | **NOT VERIFIED** | No audio/video sync analysis tooling; mouth movement observed but not measurable against audio. |
| 6 | Classroom environment | **PASS** | Bright sunlit classroom, green chalkboard, wooden desks/chairs, bookshelf, window, wall art. Consistent with `LOC_001`. |
| 7 | Educational accuracy | **PASS with caveat** | Letter A clearly presented; the clip also carries the **airplane (avion) association**, which belongs to CLIP_002, not CLIP_001. Accurate as a letter-A/avion scene; **not a clean CLIP_001 reference**. |
| 8 | Displayed text | **PASS** | Large white chalk capital "A" visible; in later frames a chalk airplane drawing appears beside it. No stray text. |
| 9 | Eight-second duration | **FAIL (minor)** | 7.93 s vs 8.00 s target (−0.07 s). |
| 10 | Visual quality and continuity | **PASS** | No distortion or artifacts observed across frames; framing stable. |

**Additional inspection finding (frame 1):** at ~0–1 s the character's hands are at her sides and she is **not yet pointing**; the pointing action develops after ~1.5 s. The JSON action states she "points to the uppercase letter A" without a lead-in, so the opening second is a minor action-timing deviation.

**Failure 1 — duration 7.93 s (minor).** Proposed prompt correction: add an explicit duration constraint, e.g. "Exact duration 8.0 seconds; hold the final framing for the full duration. Do not end early." Re-run only if generation is authorised and the clip fails on this basis.

**Failure 2 — CLIP_001 reference carries the CLIP_002 airplane content.** The Amina reference shows the airplane drawing beside the letter A from about 2.5 s onward (frames at 2.5 s, 3.5 s and 6.5 s), which is correct for "A comme avion" but contaminates the Introduction reference. Proposed prompt correction for CLIP_001: add a negative/scope constraint, e.g. "Letter A only. Do not include an airplane or any other A-word illustration in this clip." This keeps CLIP_001 a clean introduction and reserves the airplane for CLIP_002.

**Observation 3 — opening action.** The clip opens with hands at her sides before pointing. If a strict "points to the letter A" beat is required from frame 1, the prompt should say "turns to the board and points to the letter A within the first second."

**Regeneration:** not performed. No generation is authorised, and no generated clip exists to regenerate.

---

## 5. Clip B – Chalk Girl reference (`Girl_pointing_at_chalkboard_d23d43fa.mp4`)

| # | Criterion | Result | Evidence / note |
|---|---|---|---|
| 1 | Character appearance and consistency | **PASS** | Young Black girl, ~5–7 yrs, warm brown skin, large brown eyes. Consistent with `CHAR_001` design. |
| 2 | Yellow dress and braided hairstyle | **PASS** | Bright yellow short-sleeved dress with subtle cream/leaf pattern; box braids with multicoloured beads (red/green/blue/orange/yellow/purple). |
| 3 | Voice consistency | **NOT VERIFIED** | No STT or voice tooling. |
| 4 | French dialogue and pronunciation | **NOT VERIFIED** | No STT available. |
| 5 | Lip synchronization | **NOT VERIFIED** | No sync analysis tooling. |
| 6 | Classroom environment | **PASS** | Bright classroom, green chalkboard, wooden furniture, window. Consistent with `LOC_001`. |
| 7 | Educational accuracy | **PASS** | Letter A clearly presented and pointed at; no airplane (correct for an introduction). |
| 8 | Displayed text | **PASS** | Large white chalk capital "A" only. |
| 9 | Eight-second duration | **FAIL (minor)** | 7.93 s vs 8.00 s target (−0.07 s). |
| 10 | Visual quality and continuity | **PASS** | No distortion or artifacts observed. |

**Additional inspection finding:** the Chalk Girl clip is visually the same character design as `CHAR_001` (confirmed in `Reference_Video_Inspection_Report.md` §3 and `Reference Review.md` §3). It is therefore **reusable as a CLIP_001 reference** and does **not** require a new character entity.

**Failure — duration 7.93 s (minor).** Same proposed correction as Clip A: an explicit "exact 8.0 seconds, do not end early" constraint.

**Observation — ending action.** The prior frame inspection records the final frame showing the character presenting herself / gesturing toward her upper torso rather than holding the pointing-at-A frame to the end. If the closing beat must remain on the letter A, the prompt should specify "hold the pointing-at-A frame for the final second."

**Regeneration:** not performed (no authorisation; no generated clip to regenerate).

---

## 6. Consolidated results

| Criterion | Amina ref | Chalk Girl ref | Basis |
|---|---|---|---|
| Character appearance and consistency | PASS | PASS | Frame inspection |
| Yellow dress and braided hairstyle | PASS | PASS | Frame inspection |
| Voice consistency | NOT VERIFIED | NOT VERIFIED | No STT/voice tooling |
| French dialogue and pronunciation | NOT VERIFIED | NOT VERIFIED | No STT |
| Lip synchronization | NOT VERIFIED | NOT VERIFIED | No sync tooling |
| Classroom environment | PASS | PASS | Frame inspection |
| Educational accuracy | PASS (with CLIP_002 contamination) | PASS | Frame inspection |
| Displayed text | PASS | PASS | Frame inspection |
| Eight-second duration | **FAIL (minor, 7.93 s)** | **FAIL (minor, 7.93 s)** | ffprobe |
| Visual quality and continuity | PASS | PASS | Frame inspection |

**Historical tally:** 6 PASS / 3 NOT VERIFIED / 1 minor FAIL per clip (the FAIL is the same duration issue on both; superseded by the current 14-item checklist).

**Failures requiring a prompt correction:** duration shortfall (both clips); CLIP_001 scope contamination by the airplane illustration (Amina reference only); opening/closing action framing (minor, optional).

**No clip was regenerated.** Generation is not authorised and no generated clip exists.

---

## 7. Why actual video QA of generated clips could not be performed

1. **No generated clips exist.** A filesystem sweep found no generated media in the project or user profile.
2. **No generation path is available.** Google Flow integration is not configured (only read-only Google Drive OAuth is authorised), and no browser-harness session is attached to a signed-in Chrome (`already_running = False`, no `DevToolsActivePort`, Chrome not running).
3. **No regeneration authority.** The task rules prohibit spending credits or generating paid videos without explicit approval; the project's own QA policy requires approval before regeneration.
4. **Audio-dependent criteria cannot be verified at all** in this environment: no STT, no voice-proxy, no lip-sync analysis. This limits any clip — reference or generated — to visual criteria only.

---

## 8. Status

- Dry-run QA assessment of the two available reference clips: **complete**.
- Generated-clip QA: **not performed — no generated clips exist**.
- Regeneration: **not performed — not authorised, nothing to regenerate**.
- Prompt corrections recorded: **3** (duration constraint; CLIP_001 scope/negative prompt; optional framing constraint).
- These corrections were proposals only as of 4 December. The approved seven-file correction later applied additional source/prompt corrections (CLIP_002 camera set; CLIP_003/CLIP_004 Amina/CHAR_001 action/role wording); the seven files are hash-verified and unchanged since then.

---

_By: Hermes Agent | Week 3 Education Project | Clip QA dry-run assessment, Friday 4 December 2026_