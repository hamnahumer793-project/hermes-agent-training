# Week 3 – Prompt-to-Clip Prototype

## Objective
This week, I will work on converting educational scenarios into structured video prompts using the existing JSON V1 format.

## Tasks
- Review the Amina and Chalk Girl reference clips.
- Check the character, voice, classroom, dialogue, and visual consistency.
- Prepare and validate video prompts using JSON V1.
- Prepare two additional kindergarten scenarios: counting and shapes.
- Test the workflow with Hermes and Google Flow.
- Perform basic quality checks on the available clips.

## Progress

Week 3 documentation and read-only validation are complete. The JSON → prompt path is runnable and tested, and the submission gate is deliberately closed.

**Status**
- JSON V1 validation: **PASS** (2 scenes / 2 clips; 4 scenes / 4 clips extended) — 3 unresolved-ID warnings each.
- Scenario-to-prompt demonstration: **working and tested** (`scenario_to_prompt.py`, 8/8 tests). Read-only — no network, no submission.
- Reference clip QA — current 14-item checklist (`Video_QA_Checklist.md`): **10 PASS / 4 NOT VERIFIED or PENDING** (rows 4, 7, 8 and 13). Duration: **7.930 s — PASS within the agreed ±0.10-second tolerance** (7.930 s vs 8.00 s). Whisper/human verification (`Whisper_Investigation_Report.md`): dialogue and language **PASS**; pronunciation, lip-sync and audio clarity remain **NOT VERIFIED**.
- Historical 4 December dry-run: **6 PASS / 3 NOT VERIFIED / 1 minor FAIL** per clip, with 7.93 s recorded as a minor FAIL against an exact 8.00 s target. This is **historical only** and superseded by the current 14-item checklist and Whisper/human verification; it is retained for provenance.
- Google Flow generation: **not possible** — no Flow integration, no API, no authenticated browser session.
- Telegram approval: channel live and test message delivered with APPROVE/REJECT buttons. Callback → decision-handling path **NOT VERIFIED** until a real button press.
- Video status: the two MP4s are reference/source clips, not reproduced videos. No generated Amina video exists; no paid video generation occurred.
- Prompt-file QA tables: the tables inside `Amina_Clip_Prompts.md` and `Additional_Scenario_Prompts.md` remain **Pending** because those are protected seven-file artifacts. Current QA is in `Video_QA_Checklist.md` and `Whisper_Investigation_Report.md`.
- GitHub: the existing repository `hamnahumer793-project/hermes-agent-training` is clean at `0e56e965d6c5e557fb9c35d5dfd6dc7e2c8aab01`; the seven corrected files and these documentation updates are local-only and not yet committed or pushed.

**Evidence**
- `Week3_Final_Technical_Report.md` — final report with completed work, tests, blockers and manual actions.
- `Week3_Demonstration_Outline_15-20min.md` — walkthrough script.
- `Week3_Clip_QA_Dry_Run_Assessment.md` — **historical** 4 December 10-criterion dry-run; superseded for current status by `Video_QA_Checklist.md`.
- `Video_QA_Checklist.md` — current 14-item QA: **10 PASS / 4 NOT VERIFIED or PENDING**; duration **7.930 s PASS within ±0.10 s**.
- `Whisper_Investigation_Report.md` — human-confirmed dialogue and language for both reference clips.
- `Amina_Clip_Prompts.md` / `Additional_Scenario_Prompts.md` — prompt files; their QA tables remain Pending and are not the authoritative current QA record.
- `CLIP_001/002/003/004_Prompt_Packet.txt` — prompt packets produced by actual execution (CLIP_004 in this correction; no video generated).
- `scenario_to_prompt.py`, `test_scenario_to_prompt.py` — demonstrator and test suite.
- Earlier evidence: `Reference Review.md`, `Reference_Audio_Inspection_Report.md`, `Reference_Dialogue_Transcription.md`, `Reference_Video_Inspection_Report.md`, `Flow_Dry_Run_Report.md`, `Flow_Character_Voice_ID_Audit.md`, `Validation Report*.md`, `CLIP_003/004_Dry_Run_Report.md`. The reference reports now carry historical/superseded notes pointing to Whisper and the current checklist.
