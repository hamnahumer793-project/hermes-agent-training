---
name: week2-approval
description: Run the Week 2 interactive approval workflow for the French Letter A project. Prepares a simulated task for the nine approved scenes, sends an approval request to the authorized Telegram user with exactly two buttons (Approve / Reject), records the decision via the cp: choice-picker callback, and keeps everything simulated.
version: 0.1.0
platforms: [windows]
metadata:
  hermes:
    tags: [telegram, approval, french-letter-a, simulation, choice-picker]
    category: productivity
    requires_toolsets: [clarify]
---

# Week 2 Approval Workflow

## Purpose
Run the interactive approval workflow for the Week 2 French Letter A educational video project. The agent prepares a simulated task for the nine approved scenes, sends an approval request to the authorized Telegram user, accepts **Approve** or **Reject** decisions via the existing `cp:` choice-picker route, records the decision, and reports the outcome. No videos, images, audio, or Google Flow usage occurs.

## Source of truth
- Scenes file: `C:\Users\Missj\OneDrive\Documents\french reader\all_nine_scenes.json`
- The nine scenes are sequential numbers 1–9; the original validation confirmed **82 seconds** total and no quiz/game content.

## Workflow
1. **Read the validated scenes.** Open `all_nine_scenes.json` and confirm:
   - exactly 9 scenes,
   - scene numbers sequential from 1 to 9,
   - total `duration_seconds` = 82,
   - no quiz or game scenes.
2. **Build the simulated task.** Assemble the nine scenes in original order into a single package:
   - for each scene: `scene_number`, `title`, `duration_seconds`, `setting_environment`, `characters`, `actions`, `voice_over_language`, `voice_over_style`, `voice_over_text`;
   - keep `duration_seconds` as numbers, not text;
   - mark the whole task `SIMULATED` (no videos, images, audio, or Google Flow).
3. **Request approval.** Use the agent's `clarify` tool with `choices=["APPROVE", "REJECT"]` in a single question. On Telegram this renders exactly two inline buttons: **APPROVE** and **REJECT** through the existing `cp:` choice-picker route. Only the authorized Telegram user may answer.
4. **Record the decision.** When the authorized user taps a button, the `cp:` callback resolves the pending clarification via `clarify_gateway.resolve_gateway_clarify(clarify_id, "APPROVE"/"REJECT")`, and the agent's `clarify` flow returns the decision.
5. **Report.** Report the decision through Telegram, naming the authorized chat and the outcome.
6. **Close.** Keep it simulated; never generate videos, images, audio, or use Google Flow.

## Decision rules
- **Approved** → report "Simulated Week-2 task approved by the authorized user (9 scenes, 82 s). No videos/images/audio generated; Google Flow not used."
- **Rejected** → report "Simulated Week-2 task rejected by the authorized user."

## Scope (do not touch)
- Do not modify Google Drive settings, credentials, the original PDF, `all_nine_scenes.json`, `letter_a_scenes.json`, or the extraction skill.

## Verification checklist
- Before sending live: confirm the JSON reads 9 scenes, sequential 1–9, total 82 s.
- Before sending live: confirm the approval request shows exactly two buttons (APPROVE / REJECT) on Telegram.
- Confirm the response is recorded as `APPROVE` or `REJECT` and reported through Telegram.
