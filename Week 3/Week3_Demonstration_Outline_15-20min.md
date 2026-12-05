# Week 3 — Demonstration Outline (15–20 minutes)

**Audience:** Boss / project stakeholder
**Project:** NAN Education — CP1 French Letter A (`CP1_FR_001`)
**Prepared:** Friday, 4 December 2026
**Ground rule for the whole demo:** this is a **dry-run / read-only** demonstration. No video is generated, no credits are spent, and nothing is submitted to Google Flow. Say this out loud in the first minute so the expectation is set.

**Total: 18 minutes** (flexible 15–20). Timings are targets, not guesses about the audience.

---

## Timing overview

| # | Segment | Minutes | Cumulative |
|---|---|---|---|
| 0 | Opening and ground rules | 1.5 | 1.5 |
| 1 | Scenario retrieval | 1.5 | 3.0 |
| 2 | JSON validation | 1.5 | 4.5 |
| 3 | Prompt generation | 3.5 | 8.0 |
| 4 | Approval process (Telegram) | 2.5 | 10.5 |
| 5 | Flow interaction — what is and isn't possible | 3.0 | 13.5 |
| 6 | Clip retrieval and quality checks | 3.0 | 16.5 |
| 7 | Limitations and next steps | 2.0 | 18.5 |

If running short, cut segment 6's second half and segment 7's detail. If running long, the safest cut is the packet walkthrough in segment 3 — show the output file, don't read it aloud.

---

## 0. Opening and ground rules — 1.5 min

**Say:** "This demonstrates the Week 3 pipeline end to end up to the point where real generation would start. Everything you see is read-only: no videos, no credits, no submissions. Where something is blocked, I'll show the block rather than work around it."

**Show:** the project folder listing, so the audience sees the evidence set as a whole.

**Point to:** `Week3_Final_Technical_Report.md` as the one-page source of truth if questions come up.

---

## 1. Scenario retrieval — 1.5 min

**Show:** `JSON_V1_Week3.json` and `Additional_Scenarios_V1.json` opened side by side.

**Demonstrate:** run

```
python3 scenario_to_prompt.py --json JSON_V1_Week3.json --clip CLIP_001
```

and show that the script reads the file and selects the exact clip by ID — not by hand-editing text.

**Say:** "Retrieval is deterministic. The same ID always produces the same packet. The two extra scenarios — counting and shapes — live in the extended JSON and are selected the same way."

**Evidence:** `CLIP_001_Prompt_Packet.txt` (and the 002/003 packets).

**Do not** claim the script "connects" to anything. It reads a file.

---

## 2. JSON validation — 1.5 min

**Show:**

```
python3 validate_json_v1.py
python3 validate_additional_scenarios.py
```

**Point to:** both `PASS` lines, then the three warnings.

**Say:** "Validation checks structure, IDs, durations and dialogue integrity. It passes with three warnings — and those warnings are the unresolved Flow IDs, which is exactly the honest state. I'd rather show you a warning than a silent assumption."

**Emphasise:** the validators are the gate before prompt generation. A failing JSON never reaches prompt assembly.

---

## 3. Prompt generation — 3.5 min

**Show:** the packet for CLIP_001 (`CLIP_001_Prompt_Packet.txt`), walking only the top section: project/settings, scene, character, action, dialogue, camera, on-screen text, audio.

**Then show the QA corrections block** — this is the most important part of the segment:

**Say:** "These corrections come from the actual clip QA. They're not decoration. The 8.0-second constraint addresses a real 7.93-second drift in the references. The 'Letter A only, no airplane' line addresses a real scope bleed: the Amina reference shows the avion image from about 2.5 seconds, which belongs to CLIP_002. And the opening-action line fixes a real timing detail."

**Show the test suite passing:**

```
python3 -m unittest test_scenario_to_prompt -v
```

**Say:** "Eight tests, all passing. One of them asserts that CLIP_001 excludes the airplane and CLIP_002 keeps it — because they're different clips with different scopes. That test would have caught the opposite mistake."

**Note for the presenter:** if asked "why doesn't it just submit?", point to the `SUBMISSION GATE: CLOSED` block and the absence of any network import in the script.

---

## 4. Approval process — 2.5 min

**Show:** the Telegram test message (message id 36) with the **APPROVE / REJECT** buttons.

**Say, accurately:** "This is the real approval control, not a mock. The bot is live, it reached your chat, and the message carries a genuine two-button keyboard. I sent it as a channel test — it generates nothing."

**Be precise about what is and isn't proven:**

- **Verified:** the bot authenticates, resolves your chat, and renders the two-button approval UI.
- **Not verified:** the callback path — what happens after a button is pressed. That needs an actual press. I have not pressed it and will not press it on your behalf, because that would defeat an approval gate.

**Say:** "The honest status is 'channel live, callback path pending your press'. If you press one, I'll capture the result and we'll know whether the handler is wired."

**Do not** describe the approval flow as fully working. Don't overstate to look complete.

---

## 5. Flow interaction — what is and isn't possible — 3 min

**This is the segment that protects the project from overclaiming. Slow down here.**

**Show:** the browser probe result — the tool opened a page and reached Google Flow's public site, but the isolated profile has no login, and `/home` returned 404.

**Say:** "Two different things get confused here, and I want to separate them clearly. **Website browser automation** works — the tool can render pages. **API integration** does not exist — there is no Flow API, no Flow tool, and no video credential. So the tool can browse but cannot open *your* logged-in project."

**Explain the login gap:** the browser runs an isolated profile; it can't inherit your existing Chrome session. Opening your real project requires you to sign in inside that browser, or to attach a harness to your own Chrome — both manual.

**Say:** "I'm not going to pretend an official Flow API exists. It doesn't in this setup. Everything past this point — submission, generation, clip retrieval — is blocked, and I've shown the block rather than faked a success."

**Evidence:** `Week3_Final_Technical_Report.md` §2.1 and §6.

---

## 6. Clip retrieval and quality checks — 3 min

**Set expectations first:** "There are no generated clips. The only videos that exist are the two reference/source clips — they are not reproduced videos. So this is a dry-run QA of the references — actual inspection, not a template."

**Show:** `Week3_Clip_QA_Dry_Run_Assessment.md` as the **historical 4 December** ten-criterion record, and `Video_QA_Checklist.md` / `Whisper_Investigation_Report.md` as the current 14-item and Whisper evidence.

**Say:** "There are two QA records. The historical 4 December ten-criterion dry run was 6 PASS / 3 NOT VERIFIED / 1 minor FAIL per clip, and it is retained as history only. The current 5 December 14-item checklist is 10 PASS / 4 NOT VERIFIED or PENDING. Duration is 7.930 seconds — PASS within the agreed ±0.10-second tolerance, not a failure. Whisper transcription and human verification confirm dialogue and language; pronunciation, lip-sync and audio quality remain NOT VERIFIED. The four NOT VERIFIED or PENDING items are character actions, pronunciation, lip-sync and audio quality."

**Show the duration evidence:** `ffprobe` output (1280×720, 24 fps, 190 frames, 7.930 s) and the ±0.10-second tolerance note.

**Show the corrections:** the three QA-proposed prompt corrections and the approved seven-file corrections (CLIP_002 camera set; CLIP_003/CLIP_004 use Amina/CHAR_001 and the updated action/role wording). Be clear these are source/prompt corrections; no video was regenerated.

**Say:** "Regeneration needs your approval and there's nothing to regenerate anyway. The three-attempt cap per clip is recorded and enforced in the JSON quality-control block."

**If asked why not just regenerate:** "Because generation isn't authorised, no paid credits will be spent, and the real blocker upstream is that we don't have a working Flow path."

---

## 7. Limitations and next steps — 2 min

**Show:** the report's §5 (unresolved identifiers) and §10 (manual actions).

**Say:** "Three IDs are null — the character entity and two voice IDs. They appear as warnings in every packet and I have not invented values. Until they're real, generation can't be truthful."

**Then the honest blocker list:**

1. No Flow integration or credentials.
2. No authenticated browser session for your existing project.
3. Pronunciation, lip-sync and audio quality remain NOT VERIFIED; Whisper/human verification covers dialogue and language.
4. Telegram callback path pending your button press.
5. The GitHub repository exists at `0e56e96`, but the seven corrections and documentation updates are local-only; commit/push needs your explicit go-ahead.

**Next steps, framed as decisions for the user, not tasks you'll quietly do:**

- Set up a real Flow integration (enable the video API, register OAuth, sign in) — I can give the exact steps.
- Sign in to Flow inside the Hermes browser, or authorise attaching to your Chrome profile.
- Press APPROVE/REJECT on message 36 to complete the callback test.
- Supply the three IDs, or confirm they stay unresolved until entities exist.
- Decide on publication: the repo exists at `0e56e96`; I will not commit or push without your explicit go-ahead.
- Confirm the CLIP_002 camera (`medium shot` / `slow zoom in`) for generation; it is already set in the JSON/prompts.

**Close with:** "The pipeline is real and tested up to the gate. What's missing is authorisation and credentials, not code. I've deliberately left every blocked item labelled as blocked."

---

## Appendix A — exact commands used in this demo

```
python3 validate_json_v1.py
python3 validate_additional_scenarios.py
python3 scenario_to_prompt.py --json JSON_V1_Week3.json --clip CLIP_001
python3 scenario_to_prompt.py --json JSON_V1_Week3.json --clip CLIP_002
python3 scenario_to_prompt.py --json Additional_Scenarios_V1.json --clip CLIP_003
python3 -m unittest test_scenario_to_prompt -v
ffprobe -v error -show_entries format=duration -show_entries stream=width,height,r_frame_rate,nb_frames <clip>.mp4
```

## Appendix B — claims to avoid making

- "I generated / submitted / retrieved a clip." — Nothing was generated or submitted.
- "The Telegram approval flow works end to end." — The send/UI works; the callback path is unverified.
- "Hermes can access my Flow project." — The browser is isolated and has no login.
- "Voice, pronunciation or lip-sync passed." — Pronunciation, lip-sync and audio quality remain NOT VERIFIED; Whisper/human verification covers dialogue and language.
- "Everything is ready to go." — The gate is closed by design and stays closed without credentials and approval.

## Appendix C — if asked "can't you just do it?"

The honest answer: the blockers are credentials, authorisation and an integration that doesn't exist — not a missing command. I can prepare the integration and the exact steps, but I won't spend credits, bypass Flow restrictions, or fabricate a result to make the demo look finished.