# Video Quality Assurance Checklist
**Project:** Amina – French Letter A Lesson  
**Prepared:** 1 December 2026  
**Updated:** 5 December 2026  
**Purpose:** Quality review of generated educational video clips against the approved JSON configuration and reference materials.

> **Reference-video baseline scope:** The FFprobe technical results and the status updates in this checklist apply only to the two existing reference/source videos. They are **not** QA of generated clips. Generated-clip statuses remain Pending until the corresponding videos are generated and available for inspection.

## 1. General Quality Checks

| No. | Quality criterion | Expected result | Status | Evidence source (existing report / verified result) |
|---|---|---|---|---|
| 1 | Character appearance | Matches the approved reference | PASS — reference-video baseline (both); generated clips: Pending | `DryRun §4-6 row 1; RefVideo §2-4, §8-9; RefReview §1-3.` |
| 2 | Clothing and hairstyle | Consistent across clips | PASS — reference-video baseline (both); generated clips: Pending | `DryRun §4-6 row 2; RefVideo §2-3, §8-9; RefReview §1-3.` |
| 3 | Classroom environment | Matches the specified setting | PASS — reference-video baseline (both); generated clips: Pending | `DryRun §4-6 row 6; RefVideo §2-3, §8-9; RefReview §1-3.` |
| 4 | Character actions | Matches the approved prompt | NOT VERIFIED / PENDING — documented minor opening/closing action-timing and closing-beat deviations; not a clean match | `DryRun §4-6 action findings; RefVideo §2, §4; RefReview §1-2.` |
| 5 | Language | Correct French or English, as specified | PASS — reference-video baseline (both, human-confirmed French); generated clips: Pending | `Whisper §8-10 (later human-confirmed French); Audio §4 (earlier language-ID pending); DryRun §4-6 row 4 (pre-Whisper NOT VERIFIED); FinalTech §2.4/2.6 (outdated summary).` |
| 6 | Dialogue | Matches approved script | PASS — reference-video baseline (Amina exact; Chalk Girl spoken content matches with punctuation/spacing note); generated clips: Pending | `Whisper §8-10 (later human-confirmed; Girl coverage 0.00–7.00 s); DialogueTranscription §1-8 (earlier no-STT); Audio §6; DryRun §4-6 row 4 (pre-Whisper); FinalTech §2.4/2.6 (outdated summary).` |
| 7 | Pronunciation | Clear and appropriate for young learners | NOT VERIFIED / PENDING — no explicit pronunciation verdict recorded | `Audio §5, §8-9; DialogueTranscription §6, §8; DryRun §4-6 row 4; Whisper §8-10 (dialogue only; no pronunciation verdict); FinalTech §2.4/2.6.` |
| 8 | Lip synchronization | Consistent with spoken dialogue | NOT VERIFIED / PENDING — no sync measurement | `DryRun §4-7 row 5; RefVideo §7; RefReview §5.` |
| 9 | On-screen text | Correct spelling and formatting | PASS — reference-video baseline (both); generated clips: Pending | `DryRun §4-6 row 8; RefVideo §2, §4, §8-9; RefReview §1-3.` |
| 10 | Video duration | Matches the specified clip duration | PASS — reference-video baseline (both; 7.930 s vs 8.00 ±0.10 s, delta −0.070 s); generated clips: Pending | `FFprobe/validator output (7.930 s, −0.070 s, PASS ±0.10 s); DryRun §3, §6 row 9 (7.93 s, minor FAIL vs exact 8.00 s); RefVideo §1, §8-9; RefReview §1-3; Validation Report.md §2 / Validation Report - Additional Scenarios.md §2 (8 s JSON target).` |
| 11 | Visual quality | No major distortion or visual artifacts | PASS — reference-video baseline (both; frame inspection + FFprobe technical integrity); generated clips: Pending | `DryRun §4-6 row 10; RefVideo §2, §5, §8-9; RefReview §1-2; FFprobe/validator output (technical integrity only; not visual artifacts).` |
| 12 | Educational accuracy | Content matches the learning objective | PASS with scope caveat — reference-video baseline (Chalk Girl: clean PASS; Amina: A/avion scene, not a clean CLIP_001 introduction); generated clips: Pending | `DryRun §4-6 row 7; RefVideo §2, §4, §8-9; RefReview §1-3.` |
| 13 | Audio quality | Clear speech without unwanted noise | NOT VERIFIED / PENDING — stream/codec/channels/loudness verified; clarity/unwanted noise not | `Audio §1, §7-9; DialogueTranscription §2, §8; FFprobe/validator output (stream/codec/rate/channels); Whisper §8-10 (dialogue only, not clarity/noise).` |
| 14 | Continuity | Consistent appearance, setting, and presentation | PASS — reference-video baseline (both; Amina scope caveat and Chalk Girl closing action noted); generated clips: Pending | `DryRun §4-6 row 10; RefVideo §2-4, §8-9; RefReview §1-3.` |


**Evidence key:** `DryRun` = `Week3_Clip_QA_Dry_Run_Assessment.md`; `RefVideo` = `Reference_Video_Inspection_Report.md`; `RefReview` = `Reference Review.md`; `Whisper` = `Whisper_Investigation_Report.md`; `Audio` = `Reference_Audio_Inspection_Report.md`; `DialogueTranscription` = `Reference_Dialogue_Transcription.md`; `FinalTech` = `Week3_Final_Technical_Report.md`; `FFprobe/validator` = `validate_json_v1.py` / `video_envelope.py` read-only output. `Validation Report.md` and `Validation Report - Additional Scenarios.md` are used for the 8.00 s JSON target.

**Evidence qualifications**
- **Girl transcript coverage:** The Whisper transcript for the Chalk Girl clip covers 0.00–7.00 s; no segment was produced for the final 0.93 s. Human confirmation is for the transcript; the final 0.93 s is not separately transcribed.
- **Duration:** 7.930 s is PASS under the approved ±0.10 s tolerance (delta −0.070 s), but the dry-run and final technical report previously recorded the same 0.07 s shortfall as a minor FAIL against exact 8.00 s. The PASS is tolerance-based, not an exact-8.00 s match.
- **Whisper scope:** Whisper/human listening confirms dialogue content; it is not a separate pronunciation verdict. #7 remains NOT VERIFIED/PENDING.
- **FFprobe scope:** FFprobe establishes technical integrity and stream facts (container/codec/resolution/frame rate/frame count/audio presence/codec/sample rate/channels), not visual distortion/artifacts or audio clarity/unwanted noise. #11 remains PASS only with the frame-inspection basis; #13 remains NOT VERIFIED/PENDING for clarity/noise.
- **Timeline for #5/#6:** The 4 December dry-run and no-STT reports record dialogue as NOT VERIFIED; the later Whisper report records human-confirmed French dialogue. The later report is the basis for the current PASS; earlier reports remain cited for traceability.

## 2. Reference-Video Technical Envelope (FFprobe)

> **Scope:** This section records read-only FFprobe/SHA-256 results for the two existing reference/source videos only. It is **not** QA of generated clips. The 14-item checklist in section 1 is the semantic QC checklist; this table is the technical evidence.

**Method:** `validate_json_v1.py` calls the library-only `video_envelope.py` helper, which runs read-only `ffprobe -show_format -show_streams -count_frames` and computes SHA-256. No media was modified, converted, trimmed, or re-encoded. The check uses the container/format duration; the video stream duration is 7.916667 s. The 7.930 s result is PASS within the ±0.10 s tolerance, not a FAIL.

| Check | Amina reference | Chalk Girl reference | Expected | Status |
|---|---|---|---|---|
| File existence | present | present | present | PASS |
| Size | 1,268,894 bytes | 2,093,271 bytes | recorded sizes | PASS |
| SHA-256 | `0cc8d0b4f6b39b7b64fd870faeaba614bec5e3ae05520467acd810a049ee6239` | `182c160e992ec465b2de0936ba5f14b8d1cf32a1967ab5e66e6f7df272cc29df` | recorded hashes | PASS |
| Container | `mov,mp4,m4a,3gp,3g2,mj2` | `mov,mp4,m4a,3gp,3g2,mj2` | MP4 | PASS |
| Video codec | `h264` | `h264` | `h264` | PASS |
| Audio codec | `aac` | `aac` | `aac` | PASS |
| Resolution | 1280x720 | 1280x720 | 1280x720 | PASS |
| Frame rate | 24 fps | 24 fps | 24 fps | PASS |
| Frame count | 190 | 190 | 190 | PASS |
| Duration vs JSON target | 7.930 s (delta −0.070 s) | 7.930 s (delta −0.070 s) | 8.00 s ±0.10 s | PASS |
| Audio presence | 1 stream | 1 stream | at least one | PASS |
| Audio sample rate | 48,000 Hz | 48,000 Hz | 48,000 Hz | PASS |
| Audio channel count | 2 | 2 | 2 | PASS |

**Result:** 13/13 technical checks PASS for each reference video; 0 FAIL; 0 NOT VERIFIED.

## 3. Clip-Level Review

**CLIP_001 – Amina Introduction**

Expected: Amina points to the uppercase letter A on the chalkboard. French introductory dialogue should be used.

**CLIP_002 – A comme avion**

Expected: Amina points to an airplane illustration and the uppercase letter A. French dialogue should explain the connection between A and avion.

**CLIP_003 – Counting 1 to 5**

Expected: Numbers 1–5 appear in the correct order, with appropriate French counting dialogue.

**CLIP_004 – Geometric Shapes**

Expected: Circle, triangle, and square are displayed and identified correctly in French.

## 4. Review Status

No generated outputs have been evaluated yet. Generated-clip checks remain Pending until the corresponding videos are generated and available for inspection.

The two existing reference/source videos have a technical baseline recorded in section 2. The status column in section 1 reflects that reference-video baseline only. Items 4, 7, 8, and 13 remain NOT VERIFIED / PENDING for both reference videos for the reasons stated in their status cells. PASS entries in the reference-video baseline do not imply that any generated clip has passed QA.

## 5. Evaluation Procedure

For each generated clip:

1. Compare the character and environment with the approved references.
2. Check spoken dialogue, language, and pronunciation.
3. Verify educational accuracy and on-screen text.
4. Check duration, lip synchronization, and visual quality.
5. Record any issues and proposed corrections.
6. Submit failed clips for human review before any regeneration.

**Regeneration limit:** Maximum three attempts per clip, subject to approval.

**Current status:** Reference-video technical baseline complete (13/13 FFprobe checks PASS for each reference video). Generated-clip QA: not performed; no generated clips exist. QA checklist prepared; generated-video evaluation pending.