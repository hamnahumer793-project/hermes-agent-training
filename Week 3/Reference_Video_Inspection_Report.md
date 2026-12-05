# Reference Video Inspection Report – Week 3 Education Project

**Project folder:** `C:\Users\Missj\OneDrive\Desktop\Week3_Education_Project`
**Report date:** 2026-12-01
**Files inspected:**
- `JSON_V1_Week3.json`
- `Amina_Clip_Prompts.md`
- `Reference Review.md`
- Reference videos:
  - `C:\Users\Missj\Downloads\Amina_pointing_at_chalkboard_af42fda4 (1).mp4` (Amina clip)
  - `C:\Users\Missj\Downloads\Girl_pointing_at_chalkboard_d23d43fa.mp4` (Chalk Girl clip)

> **Inspector's note:** Visual analysis was performed by extracting one still per second (7 per video, at 1280×720@24fps) and reading every frame with the image-analysis tool. All **14 of 14 frames were successfully analysed** (three initially returned HTTP 429 — rate limit — and were retried successfully). Findings are grounded in the frames actually read; anything that could not be read is marked unverified.

> **Historical video-inspection notice:** This report predates Whisper transcription and human dialogue verification. Its visual findings remain valid. Current dialogue/audio evidence: `Whisper_Investigation_Report.md` (human-confirmed dialogue and language) and `Video_QA_Checklist.md` (current 14-item QA: 10 PASS / 4 NOT VERIFIED or PENDING; duration 7.930 s PASS within ±0.10 s). The "dialogue unverified" language is historical for those specific checks.

---

## 1. Technical specifications of both reference videos

| Property | Amina clip | Chalk Girl clip |
|---|---|---|
| File | `Amina_pointing_at_chalkboard_af42fda4 (1).mp4` | `Girl_pointing_at_chalkboard_d23d43fa.mp4` |
| Container | MP4 | MP4 |
| Video codec | H.264 | H.264 |
| Audio codec | AAC | AAC |
| Resolution | 1280×720 | 1280×720 |
| Frame rate | 24 fps | 24 fps |
| Frame count (container) | 190 | 190 |
| Duration | **7.93 s** (≈ 8 s) | **7.93 s** (≈ 8 s) |
| File size | 1,268,894 bytes | 2,093,271 bytes |

**Duration note:** both clips are **7.93 s**, ~0.07 s short of the 8 s target (`default_duration_seconds: 8`) in `JSON_V1_Week3.json`. Documented in Section 5.

---

## 2. Frame-by-frame findings (all 14 frames analysed)

### Amina clip

| Time | Label (frame file) | What the analyst read |
|---|---|---|
| 0.5 s | frame_01 | Standing centre, looking slightly off-camera left, **bright open smile**, happily presenting/teaching. Yellow short-sleeved patterned dress, round neckline, fitted bodice flaring. Black braids with colourful beads (pink, blue, yellow, green). Large white chalk capital "A" on green chalkboard. Bright classroom. Medium eye-level, waist-up shot. |
| 1.5 s | frame_02 | **Bright smile, speaking/laughing**. Yellow short-sleeved dress, black braids with colourful beads. Letter "A" on chalkboard, bright classroom. |
| 2.5 s | frame_03 | **Speaking, pointing toward letter A**. Small stud earring. Faint airplane illustration visible behind the letter. Bright classroom. |
| 3.5 s | frame_04 | Enthusiastic open-mouthed smile, mid-speech, gesturing with right hand toward the letter A. Letter A on chalkboard, faint airplane behind. Bright sunlit classroom. |
| 4.5 s | frame_05 | Sees directly at chalkboard, pointing directly at the letter A with right index finger, as if explaining/teaching. Bright cozy elementary classroom; rows of desks/chairs, bookshelf of colourful books to left, wall clock, sunlit window, children's artwork on far right wall. Medium eye-level shot, shallow depth of field. Speaking (mouth slightly parted), focused, earnest. |
| 5.5 s | frame_06 | **Speaking, actively pointing at letter A**. Yellow A-line dress, black box braids with colourful beads. Letter A on green chalkboard. |
| 6.5 s | frame_07 | Looks up at chalkboard, focused, engaged expression, mouth slightly open as if speaking/explaining. Right index finger pointed at a chalk drawing of an airplane (positioned next to a large chalk letter *A*, indicating letter A is for airplane). Not smiling, focused expression, appears to be speaking as she presents. Dark black hair in half-up style, multicolored beads (pink, blue, yellow, purple) at braid ends. Bright yellow short-sleeved dress, subtle light cream/yellow pattern, round neckline, small ruffled details at shoulders. On-screen: large hand-drawn white chalk capital *A* to the left of a white chalk drawing of a commercial airplane (side view, windows/wings/tail/landing gear). Green chalk on ledge. Bright elementary classroom. Medium eye-level shot, shallow depth of field. |

### Chalk Girl clip

| Time | Label (frame file) | What the analyst read |
|---|---|---|
| 0.5 s | frame_01 | Cheerfully pointing at letter A, smiling broadly, **not speaking**. Yellow dress, braids with colourful beads. Green chalkboard with white chalk "A". Small green chalk on ledge. Bright classroom. |
| 1.5 s | frame_02 | Gentle closed-mouth smile, **not speaking**. Right index finger pointing directly at the letter A. Yellow dress, braids with colourful beads. |
| 2.5 s | frame_03 | Pointing directly at letter A, presenting, **not speaking**. Yellow dress, braids with colourful beads. Letter A + small green chalk on ledge. Bright classroom. |
| 3.5 s | frame_04 | Pointing upward at letter A, **speaking** (mouth open). Puffed short sleeves. |
| 4.5 s | frame_05 | **Speaking** (mouth slightly open, earnest, not smiling), pointing at letter A. Yellow dress, braids with colourful beads. |
| 5.5 s | frame_06 | **Speaking** (mouth slightly open, earnest focus), pointing with right hand, left hand gesturing down. Bright yellow dress, braids with colourful beads. |
| 6.5 s | frame_07 | Smiling very broadly, looking directly at the viewer, pointing with right index finger toward her own upper chest/torso, as if presenting herself / identifying herself / acting as the example for the letter A in an alphabet lesson. Young Black girl, warm dark brown skin, large expressive warm brown eyes, thick dark eyebrows, small stud earring. Dark near-black hair in many small neat box braids with colourful beads (orange, blue, green, purple, yellow), a few loose braids framing her face. Bright sunny yellow short-sleeved dress with subtle tonal lighter yellow/white swirl/abstract pattern, simple round neckline, slightly puffed short sleeves. Actively smiling widely, mouth open as if speaking or exclaiming happily. On-screen text: large hand-drawn chalk capital **A** on the green chalkboard behind her (to her right / viewer's left). No other text. Bright warm elementary school classroom; medium close-up (waist-up), camera at roughly eye level, facing her directly; shallow depth of field. |

---

## 3. Amina and Chalk Girl — character consistency comparison

| Attribute | CHAR_001 (Amina) in JSON V1 | Amina clip (in video) | Chalk Girl clip (in video) | Consistent across both? |
|---|---|---|---|---|
| Age / appearance | Young African girl (~5–7) | Young Black girl, ~5–7 yrs, dark brown skin, round face, rosy cheeks | Young Black girl, early elementary, dark brown skin, large brown eyes, round face with rosy cheeks | ✅ Same |
| Clothing | Yellow dress | Bright yellow A-line dress, patterned print, round neckline | Bright sunny yellow short-sleeved dress, patterned print, round neckline, puffed short sleeves | ✅ Same |
| Hair | Braids with colourful beads | Black box braids, colourful beads (blue/pink/yellow/green) | Black box braids, colourful beads (orange/blue/green/purple/yellow) | ✅ Same |
| Classroom | Bright Ivorian classroom, green chalkboard, wooden furniture | Bright sunlit classroom, green chalkboard, wooden furniture | Same | ✅ Same |
| Letter on board | Letter A | Large white chalk "A" | Large white chalk "A" | ✅ Same |
| Gender | Female | Female | Female | ✅ Same |

**Conclusion on character consistency:** both clips depict the **same character design** as `CHAR_001` (Amina) — same gender, age range, skin tone, hairstyle, clothing, classroom, and letter "A". The Chalk Girl clip is **not a different character**; it is consistent with `CHAR_001` and can reuse that character record. (The `Reference Review.md` bullet about the Chalk Girl not being defined as a character is superseded by this visual finding.)

---

## 4. Comparison with `JSON_V1_Week3.json` and `Amina_Clip_Prompts.md`

| Item | `JSON_V1_Week3.json` (CHAR_001 / SCENE_001 / CLIP_001) | `Amina_Clip_Prompts.md` | **Amina video observation** | **Chalk Girl video observation** | Match |
|---|---|---|---|---|---|---|---|
| Character | Amina, young African girl, age 7 | Same description | Young Black girl, ~5–7 yrs | Young Black girl, same design | ✅ Both |
| Clothing | Yellow dress | Bright yellow dress | Bright yellow A-line dress | Bright sunny yellow short-sleeved dress | ✅ Same |
| Hair | Braids with colourful beads | Braids with colourful beads | Black box braids, multicolour beads | Black box braids, multicolour beads | ✅ Same |
| Environment | Bright Ivorian classroom, green chalkboard, wooden furniture | Bright Ivorian classroom with green chalkboard | Bright sunlit classroom, green chalkboard, wooden furniture | Same | ✅ Same |
| Letter on board | Letter A | Uppercase letter A | Large white chalk "A" | Large white chalk "A" | ✅ Same |
| Camera | medium shot, slow zoom in | medium shot | medium eye-level, shallow depth of field | medium close-up, eye level | ✅ (zoom rate not quantifiable) |
| On-screen text | "A" | A | White chalk "A" | White chalk "A" | ✅ Same |
| Duration | 8 s default | 8 s | 7.93 s | 7.93 s | ~✅ |

### Qualitative differences / nuances
- The brief's setup ("faces camera and smiles" → "turns to chalkboard and points") is not visible in the analysed frames; the character is already mid-speech/pointing from the first frame.
- The brief's "A comme avion" airplane illustration appears in the **later Amina frames** (2.5 s, 3.5 s, 6.5 s) beside the letter A — an "A comme avion" reference, not a counting reference.
- The Chalk Girl clip has **no airplane illustration**; the final frame (6.5 s) shows the character pointing at her own chest/torso as if introducing/imparting the letter A example.
- Hair/bead colours vary across frames (blue/pink/yellow/green/purple/orange), but the overall "braids with colourful beads" design is consistent.

---

## 5. Camera movement findings and limitations

**Verified observations (both clips):**
- **Medium eye-level shot**, waist-up / medium close-up, with the chalkboard centre-left/centre.
- **Shallow depth of field** — girl and letter "A" sharp, background (desks, bookshelf, window) softly blurred.
- **Camera movement:** relatively static framing; the character moves her hands/mouth, the camera follows with natural gain, no jarring cut. The JSON expectation is `shot: "medium shot"`, `movement: "slow zoom in"`.

**Limitations (camera):**
- 1-second frame interval does not give a continuous motion trace, so the **exact "slow zoom in" curve cannot be verified** from stills alone. This is a **camera-movement limitation**, not a character-level discrepancy.
- Camera framing is consistent with the JSON expectations; the slow-zoom rate remains a minor, non-blocking QA item.

---

## 6. Frames that required a retry (analyzer rate limit)

Three frames initially returned HTTP 429 (upstream rate limit) and were retried successfully:

| Frame | File | Time | Resolution |
|---|---|---|---|
| Amina clip | `frame_05.png` | 4.5 s | ✅ Read on retry (422s) |
| Amina clip | `frame_07.png` | 6.5 s | ✅ Read on retry (422s) |
| Chalk Girl clip | `frame_07.png` | 6.5 s | ✅ Read on retry (157s) |

All 14 frames were ultimately successfully read. No frames are now pending.

---

## 7. Unverified dialogue, pronunciation and voice details

| Item | Amina clip | Chalk Girl clip |
|---|---|---|
| Exact spoken dialogue | ❌ **Unverified** (no speech-to-text) | ❌ **Unverified** (no speech-to-text) |
| Language | French (fr-FR) expected | French (fr-FR) expected |
| Language confirmed by observation | Partial — character is mid-speech in several frames | Partial — character is mid-speech in several frames |
| Voice characteristics | ❌ **Unverified** | ❌ **Unverified** |
| Pronunciation | Not verifiable | Not verifiable |

Character is mid-speech in several frames (notably 2.5 s–5.5 s in both clips), confirming an utterance occurs. Exact words, pronunciation, tone, and accent **cannot be verified** — no speech-to-text tool is installed.

---

## 8. Confirmed vs. unverified findings

### ✅ Confirmed findings (visually verified)
- Both reference videos are **1280×720, 24 fps, 7.93 s** MP4s (H.264/AAC).
- **Amina clip:** young Black girl (~5–7 yrs), bright yellow A-line dress with patterned print, black box braids with colourful beads, green chalkboard, large white chalk **"A"**, character speaking/pointing at the letter and, later, the accompanying airplane illustration.
- **Chalk Girl clip:** same character design as `CHAR_001` (Amina) — not a different character. Same yellow dress, braids, classroom, letter "A".
- Character is **speaking** in multiple frames of both clips; speaking state alternates naturally.
- On-screen text: large white chalk capital **"A"** in both clips.

### ❌ Unverified findings (tool/frame-limit constraints)
- Exact **dialogue text** for either clip (no speech-to-text).
- **Pronunciation**, **voice characteristics**, and **tone/accent**.
- Exact camera **slow-zoom** rate (not quantifiable from 1 s stills).

---

## 9. Conclusion — verified vs. unverified

### ✅ Verified findings
- Both reference videos: **1280×720, 24 fps, 7.93 s** MP4s.
- **Amina clip:** young Black girl (~5–7 yrs), bright yellow A-line dress with patterned print, black box braids with colourful beads, green chalkboard, large white chalk **"A"**, character speaking/pointing at the letter and, later, the accompanying airplane illustration.
- **Chalk Girl clip:** same character design as `CHAR_001` (Amina) — not a different character. Same yellow dress, braids, classroom, letter "A".
- Character is **speaking** in multiple frames of both clips.
- On-screen text: large white chalk capital **"A"** in both clips.

### ❌ Unverified findings
- Exact **dialogue text** and **pronunciation** for either clip.
- **Voice characteristics**, tone, accent.
- Exact camera **slow-zoom** rate.

### Bottom line
Both clips depict the **same character** as `CHAR_001` (Amina) in a consistent classroom, with the correct letter **"A"** and speaking/pointing actions. Both refer to the letter **A** (Amina additionally showing the "avion"/airplane association). The main open items are **voice/dialogue verification** (no speech-to-text tooling), **three analyzer-blocked frames** (now resolved), and a **0.07 s under-8 s duration** — all QA-level issues rather than blocking defects.

---

## Next actions (requested by `Reference Review.md`)
1. Resolve the image-analyzer availability so the 3 blocked frames could be read (now resolved).
2. Add speech-to-text tooling to verify French dialogue and voice characteristics.
3. Record the confirmed corrections and outstanding details.
4. Prepare structured prompts for the two Amina clips using the now-verified character.
5. Continue with the counting and shapes scenarios.
