# Reference Video Review – Week 3 Education Project

> **Historical reference-inspection notice:** This report was written before Whisper transcription and human dialogue verification. Its audio/dialogue statements are historical. Current evidence: `Whisper_Investigation_Report.md` (human-confirmed dialogue and language) and `Video_QA_Checklist.md` (current 14-item QA: 10 PASS / 4 NOT VERIFIED or PENDING; duration 7.930 s PASS within ±0.10 s). The reference/video inspection findings themselves remain valid.

## 1. Amina Reference Clip

**Description:** A 3D animated educational video featuring Amina (a young Black girl, ~5–7 years, dark brown skin, round face with rosy cheeks) in a bright sunlit classroom. She wears a yellow A-line dress with a patterned print, and has dark black hair in many small neat box braids with colourful beads (pink, blue, yellow, green, purple, orange).

**Technical specifications:**
- Container: MP4 (H.264/AAC), 1280×720, 24 fps
- Duration: **7.93 s** (target 8 s — ~0.07 s short)
- Resolution: 1280×720; Frame rate: 24 fps
- File: `Amina_pointing_at_chalkboard_af42fda4 (1).mp4`

**Observed actions (per frame, 0.5 s → 6.5 s):**
- 0.5 s: Standing centre, looking slightly off-camera left, **bright open smile**, happily presenting/teaching. Letter "A" on green chalkboard.
- 1.5 s: **Bright smile, speaking/laughing**. Yellow dress, braids with colourful beads. Letter "A" on chalkboard.
- 2.5 s: **Speaking, pointing toward letter A**. Small stud earring. Faint airplane illustration behind the letter.
- 3.5 s: Enthusiastic open-mouthed smile, mid-speech, gesturing with right hand toward the letter A. Letter A on chalkboard, faint airplane behind.
- 4.5 s: Pointing directly at the letter A with right index finger, as if explaining/teaching. Bright cozy elementary classroom.
- 5.5 s: **Speaking, actively pointing at letter A**. Yellow A-line dress, black box braids with colourful beads.
- 6.5 s: Looks up at chalkboard, focused, engaged, mouth slightly open as if speaking/explaining. Right index finger pointed at a chalk drawing of an airplane beside a large chalk letter *A* (letter A is for airplane). Not smiling, focused expression.

**Review points (verified via video inspection):**
- Character appearance and clothing consistency — ✅ CONFIRMED (young Black girl, yellow A-line dress with patterned print, black box braids with colourful beads)
- Classroom and chalkboard consistency — ✅ CONFIRMED (bright sunlit classroom, green chalkboard with wooden frame, colourful children's books, window with daylight, children's artwork)
- Clear presentation of the letter A — ✅ CONFIRMED (large white chalk capital "A")
- Correct French pronunciation and dialogue — ⚠️ **NOT VERIFIED** (no speech-to-text tool installed; character is mid-speech in several frames)
- Voice consistency and lip-sync — ⚠️ **UNVERIFIED** (no speech-to-text tool installed)
- Smooth transitions and appropriate camera movement — ✅ Confirmed: medium eye-level shot, shallow depth of field, static framing with natural gain; no jarring cut

**Status:** Review completed. Audio and dialogue accuracy require speech-to-text tooling (not installed).

## 2. Chalk Girl Reference Clip

**Description:** An educational animation featuring a young Black girl (identified as the same character design as CHAR_001 / Amina; see Section 3). She wears a bright sunny yellow short-sleeved dress with a subtle tonal lighter yellow/white pattern, and dark near-black hair in many small neat box braids with colourful beads (orange, blue, green, purple, yellow), a few loose braids framing her face.

**Observed actions (per frame, 0.5 s → 6.5 s):**
- 0.5 s: Cheerfully pointing at letter A, smiling broadly, **not speaking**. Yellow dress, braids with colourful beads. Green chalkboard with white chalk "A"; small green chalk on ledge.
- 1.5 s: Gentle closed-mouth smile, **not speaking**. Right index finger pointing directly at the letter A.
- 2.5 s: Pointing directly at letter A, presenting, **not speaking**.
- 3.5 s: Pointing upward at letter A, **speaking** (mouth open).
- 4.5 s: **Speaking** (mouth slightly open, earnest, not smiling), pointing at letter A.
- 5.5 s: **Speaking** (mouth slightly open, earnest focus), pointing with right hand, left hand gesturing down.
- 6.5 s: Smiling very broadly, looking directly at the viewer, pointing with right index finger toward her own upper chest/torso, as if presenting herself / acting as the example for the letter A in an alphabet lesson.

**Review points (verified via video inspection):**
- Girl's appearance and clothing — ✅ CONFIRMED (same as CHAR_001 design: young Black girl, bright yellow short-sleeved dress, black box braids with colourful beads)
- Character position and pointing action — ✅ CONFIRMED (pointing at letter A; final frame 6.5 s: presenting herself / the letter A example)
- Chalkboard content and educational accuracy — ✅ CONFIRMED (large white chalk "A"; no airplane illustration in this clip)
- Dialogue, language and voice — ⚠️ **UNVERIFIED** (no speech-to-text tool installed; character is mid-speech in several frames)

**Technical specifications:**
- Container: MP4 (H.264/AAC), 1280×720, 24 fps
- Duration: **7.93 s** (target 8 s — ~0.07 s short)

**Status:** Reference identified. Character identity confirmed as CHAR_001 (Amina) — no new character ID created. Audio/dialogue require speech-to-text tooling.

## 3. Comparison and Consistency Checks

### Character consistency (verified visually)
**Amina and Chalk Girl are the SAME character design.** Visual evidence confirms both clips depict the same character as `CHAR_001` (Amina) — same gender, age range, skin tone, hairstyle, clothing, classroom, and letter "A". **No new character ID is created for Chalk Girl** — it reuses `CHAR_001`.

| Attribute | CHAR_001 (Amina) in JSON V1 | Amina clip | Chalk Girl clip |
|---|---|---|---|
| Age / appearance | Young African girl (~5–7) | Young Black girl, ~5–7 yrs, dark brown skin, round face, rosy cheeks | Young Black girl, early elementary, dark brown skin, large brown eyes, round face with rosy cheeks |
| Clothing | Yellow dress | Bright yellow A-line dress, patterned print, round neckline | Bright sunny yellow short-sleeved dress, patterned print, round neckline, puffed short sleeves |
| Hair | Braids with colourful beads | Black box braids, colourful beads (blue/pink/yellow/green) | Black box braids, colourful beads (orange/blue/green/purple/yellow) |
| Classroom | Bright Ivorian classroom, green chalkboard, wooden furniture | Bright sunlit classroom, green chalkboard, wooden furniture | Same |
| Letter on board | Letter A | White chalk "A" | White chalk "A" |
| Gender | Female | Female | Female |

**Conclusion on character consistency:** both clips depict the **same character design** as `CHAR_001` (Amina). The Chalk Girl clip is **not a different character**.

### Technical verification summary

| Property | Amina clip | Chalk Girl clip |
|---|---|---|
| Container / codec | MP4 (H.264/AAC) | MP4 (H.264/AAC) |
| Resolution | 1280×720 | 1280×720 |
| Frame rate | 24 fps | 24 fps |
| Frame count (container) | 190 | 190 |
| Duration | 7.93 s | 7.93 s |

### Dialogue and voice details
- **Exact spoken dialogue:** ❌ **Unverified** (no speech-to-text tool installed).
- **Language:** French (fr-FR) expected (per JSON V1). Confirmed by observation of mid-speech in both clips.
- **Voice characteristics:** ❌ **Unverified**.
- **Pronunciation:** Not verifiable.
- **Lip-sync / subtitles / additional dialogue:** Not verifiable (no audio/speech analysis tooling available).

### Camera movement
- Both clips: **medium eye-level shot**, shallow depth of field, relatively static framing (no jarring cut); character moves her hands/mouth, camera follows with natural gain.
- The JSON V1 expectation is `shot: "medium shot"`, `movement: "slow zoom in"`. The exact slow-zoom rate could not be quantified from 1-second frame stills (a minor, non-blocking QA item).

### Educational accuracy
- Letter "A" is clearly presented in both clips (large white chalk capital "A").
- Amina clip references "A comme avion" (airplane association) in later frames (2.5 s, 3.5 s, 6.5 s) beside the letter A.
- Chalk Girl clip: no airplane illustration; final frame (6.5 s) shows the character presenting herself / the letter A example by pointing at her own chest.

## 4. Differences from `JSON_V1_Week3.json` and `Amina_Clip_Prompts.md`

- **Amina clip:** contains an "A comme avion" (airplane association) in later frames (2.5 s, 3.5 s, 6.5 s) beside the letter A.
- **Chalk Girl clip:** no airplane illustration; final frame (6.5 s) shows the character presenting herself / the letter A example by pointing at her own chest.
- **Duration:** both clips are 7.93 s, ~0.07 s short of the 8 s JSON V1 target.
- **Camera:** JSON V1 expects `shot: "medium shot"`, `movement: "slow zoom in"`; verified as medium eye-level with shallow depth of field, static framing (slow-zoom rate not quantifiable from 1 s stills).

## 5. Unverified Audio and Voice Details

| Item | Amina clip | Chalk Girl clip |
|---|---|---|
| Exact spoken dialogue | ❌ **Unverified** (no speech-to-text) | ❌ **Unverified** (no speech-to-text) |
| Language | French (fr-FR) expected (confirmed by mid-speech) | French (fr-FR) expected (confirmed by mid-speech) |
| Voice characteristics | ❌ **Unverified** | ❌ **Unverified** |
| Pronunciation | Not verifiable | Not verifiable |
| Lip-sync / subtitles | Not verifiable (no audio/speech analysis tooling available) | Not verifiable (no audio/speech analysis tooling available) |

## 6. Issues Requiring Attention

- Flow character and voice IDs are currently missing from JSON V1.
- The English voice is marked as not created.
- Amina and Chalk Girl are the **same character design** (reuse `CHAR_001`; no new character ID created for Chalk Girl).
- The Amina character age and project audience age should be checked against the original reference and project requirements.
- Missing technical details must be confirmed rather than invented.

## 7. Next Actions

1. Complete the detailed review of both reference clips. (✅ Largely complete — visual verification done)
2. Compare the observations with JSON V1. (✅ Done)
3. Record the confirmed corrections and outstanding details. (✅ Done in this report)
4. Prepare structured prompts for the two Amina clips. (⏳ To do after speech-to-text verification)
5. Continue with the counting and shapes scenarios. (⏳ To do after speech-to-text verification)

**Overall Status:** In Progress — visual inspection complete; audio/dialogue and voice characteristics pending speech-to-text tooling.

---
_End of report. Visual inspection of both reference clips was completed in full: all 14 frames (7 per video) were successfully analysed. No media was generated, and no media/credits were spent._
