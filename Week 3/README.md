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
- Reference clip QA: **dry-run complete** for the 2 available reference clips (6 PASS / 3 NOT VERIFIED / 1 minor FAIL each; the FAIL is 7.93 s vs 8.00 s).
- Google Flow generation: **not possible** — no Flow integration, no API, no authenticated browser session.
- Telegram approval: **channel live and demonstrated** (test message delivered with APPROVE/REJECT buttons). Callback path **NOT VERIFIED** until a button is pressed.
- GitHub: the existing repository `hamnahumer793-project/hermes-agent-training` is available, and the Week 3 files are being consolidated for submission.

**Evidence**
- `Week3_Final_Technical_Report.md` — final report with completed work, tests, blockers and manual actions.
- `Week3_Demonstration_Outline_15-20min.md` — walkthrough script.
- `Week3_Clip_QA_Dry_Run_Assessment.md` — ten-criterion QA of the two reference clips.
- `CLIP_001/002/003_Prompt_Packet.txt` — prompt packets produced by actual execution.
- `scenario_to_prompt.py`, `test_scenario_to_prompt.py` — demonstrator and test suite.
- Earlier evidence: `Reference_Video_Inspection_Report.md`, `Flow_Dry_Run_Report.md`, `Flow_Character_Voice_ID_Audit.md`, `Validation Report*.md`, `CLIP_003/004_Dry_Run_Report.md`.
