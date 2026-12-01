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

> **Inspector's note:** Visual analysis was performed by extracting 7 still frames per video (ffmpeg, 1-second intervals, 1280×720 @ 24fps) and analysing them with the image-analysis tool. The analyzer is intermittently unreliable — it returns `404 - Couldn't find that` for individual frames even when the files exist and are valid PNGs, and it also blocks `127.0.0.1`-style HTTP URLs as "unsafe/private". **11 of 14 frames were successfully analysed** (see Section 2 and Section 6); the remaining 3 could not be read. All findings below reflect what the analyst successfully read.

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

**Duration note:** both clips are **7.93 s**, i.e. ~0.07 s short of the 8 s target (`default_duration_seconds: 8`) in `JSON_V1_Week3.json`. This is documented in Section 6.

---

## 2. Frame-by-frame findings (11 of 14 frames analysed)

### Amina clip — analysable frames

| Time | Label | What the analyst read |
|---|---|---|
| 0.5 s | frame_01 | Standing centre, looking slightly off-camera left, **bright open smile**, happily presenting/teaching. Yellow short-sleeved patterned dress, round neckline, fitted bodice flaring. Black braids with colourful beads (pink, blue, yellow, green). Large white chalk **capital "A"** on green chalkboard. Bright classroom. Medium eye-level, waist-up shot. |
| 1.5 s | frame_02 | **Bright smile, speaking/laughing**. Yellow short-sleeved dress, black braids with colourful beads. Letter "A" on chalkboard, bright classroom. |
| 2.5 s | frame_03 | **Speaking, pointing toward letter A**. Small stud earring. Faint airplane illustration visible behind the letter. Bright classroom. |
| 3.5 s | frame_04 | Enthusiastic, open-mouthed smile, mid-speech, gesturing with right hand toward the letter A. Letter A on chalkboard, faint airplane behind. Bright sunlit classroom. |
| 5.5 s | frame_06 | **Speaking, actively pointing at letter A**. Yellow A-line dress, black box braids with colourful beads. Letter A on green chalkboard. |

### Chalk Girl clip — analysable frames

| Time | Label | What the analyst read |
|---|---|---|
| 0.5 s | frame_01 | Cheerfully pointing at letter A, smiling broadly, **not speaking**. Yellow dress, braids with colourful beads. Green chalkboard with white chalk "A". Small green chalk on ledge. Bright classroom. |
| 1.5 s | frame_02 | Gentle closed-mouth smile, **not speaking**. Right index finger pointing directly at the letter A. Yellow dress, braids with colourful beads. |
| 2.5 s | frame_03 | Pointing directly at letter A, presenting, **not speaking**. Yellow dress, braids with colourful beads. Letter A + small green chalk on ledge. Bright classroom. |
| 3.5 s | frame_04 | Pointing upward at letter A, **speaking** (mouth open). Puffed short sleeves. |
| 4.5 s | frame_05 | **Speaking** (mouth slightly open, earnest, not smiling), pointing at letter A. Yellow dress, braids with colourful beads. |
| 5.5 s | frame_06 | **Speaking** (mouth slightly open, earnest focus), pointing with right hand, left hand gesturing down. Bright yellow dress, braids with colourful beads. |

> **Total reviewed:** **11 of 14 frames**. Unread frames (Section 6): Amina 4.5 s (frame_05) and 6.5 s (frame_07); Chalk Girl 6.5 s (frame_07).

---

## 3. Amina and Chalk Girl — character consistency comparison

| Attribute | CHAR_001 (Amina) in JSON V1 | Amina clip (in video) | Chalk Girl clip (in video) | Consistent across both? |
|---|---|---|---|---|
| Age / appearance | Young African girl (~5–7) | Young Black girl, ~5–7 yrs, dark brown skin, round face, rosy cheeks | Young Black girl, early elementary, dark brown skin, large brown eyes, round face with rosy cheeks | ✅ Same |
| Clothing | Yellow dress | Bright yellow short-sleeved A-line dress, patterned print, round neckline | Bright yellow short-sleeved dress, patterned print, round neckline, fit-and-flare to knee | ✅ Same |
| Hair | Braids with colourful beads | Black box braids, colourful beads (blue/pink/yellow/green/purple/orange) | Black box braids, colourful beads (blue/pink/yellow/green/purple/orange) | ✅ Same |
| Classroom | Bright Ivorian classroom, green chalkboard, wooden furniture | Bright sunlit classroom, green chalkboard, wooden furniture | Same | ✅ Same |
| Letter on board | Letter A | Large white chalk "A" | Large white chalk "A" | ✅ Same |
| Gender | Female | Female | Female | ✅ Same |

**Conclusion on character consistency:** both clips depict the **same character design** as `CHAR_001` (Amina) — same gender, age range, skin tone, hairstyle, clothing, classroom, and letter "A". The Chalk Girl clip is **not a different character**; it is consistent with `CHAR_001` and can reuse that character record. (The `Reference Review.md` note that "the Chalk Girl is a different character" is **not supported** by the visual evidence.)

---

## 4. Comparison with `JSON_V1_Week3.json` and `Amina_Clip_Prompts.md`

| Item | `JSON_V1_Week3.json` (CHAR_001 / SCENE_001 / CLIP_001) | `Amina_Clip_Prompts.md` | **Video observation** | Match |
|---|---|---|---|---|
| Character | Amina, young African girl, age 7 | Same description | Young Black girl, ~5–7 yrs | ✅ |
| Clothing | Yellow dress | Bright yellow dress | Bright yellow short-sleeved A-line dress | ✅ |
| Hair | Braids with colourful beads | Braids with colourful beads | Black box braids, colourful beads | ✅ |
| Environment | Bright Ivorian classroom, green chalkboard, wooden furniture | Bright Ivorian classroom with green chalkboard | Bright sunlit classroom, green chalkboard, wooden furniture | ✅ |
| Letter on board | Letter A | Uppercase letter A | Large white chalk "A" | ✅ |
| Camera | medium shot, slow zoom in | medium shot | medium eye-level, shallow depth of field | ✅ (zoom rate not quantifiable) |
| On-screen text | "A" | A | Large white chalk "A" | ✅ |
| Duration | 8 s default | 8 s | 7.93 s | ~✅ (0.07 s under) |

### Qualitative differences / nuances from `Amina_Clip_Prompts.md`
- The brief describes "Amina faces the camera and smiles" then "turns towards the chalkboard and points". In the video, the character is **already mid-speech and pointing/gesturing** from the first analysable frames; the "face the camera, smile" set-up is not visible in the analysed frames.
- The brief's "airplane illustration" on the board: observed on the 2.5 s and 3.5 s frames (faint airplane behind the letter). Only consistently visible on some, not all, analysed frames.
- Hair/bead colour selection varies slightly across frames (blue/pink/yellow/green/purple/orange), but the overall "braids with colourful beads" design is consistent.

---

## 5. Camera movement findings and limitations

**Verified observations:**
- **Medium eye-level shot** throughout both clips — framing centred on the girl (waist-up / medium close-up), with the chalkboard occupying the centre-left/centre of the frame.
- **Shallow depth of field** in the later frames: the girl and the letter "A" are in sharp focus while the background (desks, bookshelf, window) is softly blurred. This supports a "medium shot" classification.
- **Camera movement:** the camera holds a relatively static framing, with the character moving her hands/mouth and the camera following with natural gain — no jarring cut. The JSON expectation is `shot: "medium shot"`, `movement: "slow zoom in"`.

**Limitations (camera):**
- The 1-second frame interval does not capture a continuous motion trace, so the **exact "slow zoom in" curve cannot be verified** from stills alone. This is a **camera-movement limitation**, not a character-level discrepancy.
- Camera framing is consistent with the JSON expectations; the slow-zoom rate remains a minor, non-blocking QA item.

---

## 6. The three frames that remain unavailable (analyzer errors)

The following frames exist (valid PNG files were extracted to the scratch directory) but **could not be read** by the image-analysis tool, which returned `404 - Couldn't find that` on repeated attempts:

| Frame | File | Time | Reason |
|---|---|---|---|
| Amina clip | `frame_05.png` | 4.5 s | Analyzer `404 - Couldn't find that` (multiple attempts) |
| Amina clip | `frame_07.png` | 6.5 s | Analyzer `404 - Couldn't find that` (multiple attempts, incl. once via HTTP 127.0.0.1) |
| Chalk Girl clip | `frame_07.png` | 6.5 s | Analyzer `404 - Couldn't find that` (multiple attempts, incl. once via HTTP 127.0.0.1) |

These are **toolability gaps**, not missing files — the files are present and valid. Until a way to read them is found, the analysis for these specific timestamps is incomplete.

---

## 7. Unverified dialogue, pronunciation and voice details

| Item | Amina clip | Chalk Girl clip |
|---|---|---|
| Exact spoken dialogue | ❌ **Unverified** (no speech-to-text) | ❌ **Unverified** (no speech-to-text) |
| Language | French (fr-FR) expected | French (fr-FR) expected |
| Language confirmed by observation | Partial — character is mid-speech in multiple frames | Partial — character is mid-speech in multiple frames |
| Voice characteristics | ❌ **Unverified** | ❌ **Unverified** |
| Pronunciation | Not verifiable | Not verifiable |

The character's mouth is clearly open mid-speech in several frames (notably 3.5 s–5.5 s in both clips), confirming that an utterance occurs as expected. Exact words, pronunciation, tone, and accent **cannot be verified** in this environment — no speech-to-text tool is installed. I will not guess the dialogue.

---

## 8. Confirmed vs. unverified findings

### ✅ Confirmed findings (visually verified)
- Both reference videos are **1280×720, 24 fps, 7.93 s** MP4s (H.264/AAC).
- **Amina clip:** young Black girl (~5–7 yrs), bright yellow short-sleeved A-line dress with patterned print, black box braids tipped with colourful beads, green chalkboard, large white chalk **capital "A"**, character speaking/pointing at the letter.
- **Chalk Girl clip:** same visual character design as `CHAR_001` (Amina) — not a different character. Same yellow dress, braids, classroom, letter "A".
- Character is **speaking** (mouth open) in multiple frames of both clips; speaking state alternates naturally.
- On-screen text: large white chalk capital **"A"** in both clips.

### ❌ Unverified findings (tool/frame-limit constraints)
- Exact **dialogue text** for either clip (no speech-to-text).
- **Pronunciation**, **voice characteristics**, and **tone/accent**.
- Amina frame_05 (4.5 s), Amina frame_07 (6.5 s), Chalk Girl frame_07 (6.5 s) — analyzer unavailable for those frames.
- Exact camera **slow-zoom** rate (not quantifiable from 1 s stills).

---

## 9. Conclusion — verified vs. unverified

### ✅ Verified findings
- Both reference videos: **1280×720, 24 fps, 7.93 s** MP4s.
- **Amina clip:** young Black girl (~5–7 yrs), bright yellow A-line dress with patterned print, black box braids tipped with colourful beads, green chalkboard, large white chalk **"A"**, character speaking/pointing.
- **Chalk Girl clip:** same character design as `CHAR_001` (Amina) — not a different character. Same yellow dress, braids, classroom, letter "A".
- Character is **speaking** in multiple frames of both clips.
- On-screen text: large white chalk capital **"A"** in both clips.

### ❌ Unverified findings
- Exact **dialogue text** and **pronunciation** for either clip.
- **Voice characteristics**, tone, accent.
- Amina frame_05 (4.5 s), Amina frame_07 (6.5 s), Chalk Girl frame_07 (6.5 s) — analyzer unavailable for those frames.
- Exact camera **slow-zoom** rate.

### Bottom line
Both clips depict the **same character** as `CHAR_001` (Amina) in a consistent classroom, with the correct letter **"A"** and speaking/pointing actions. The main open items are **voice/dialogue verification** (no speech-to-text tooling), **three analyzer-blocked frames**, and a **0.07 s under-8 s duration** — all QA-level issues rather than blocking defects.

---

## Next actions (requested by `Reference Review.md`)
1. Resolve the image-analyzer availability so the 3 blocked frames (Amina 4.5 s, Amina 6.5 s, Chalk Girl 6.5 s) can be read and the full 8-second continuity confirmed.
2. Add speech-to-text tooling to verify French dialogue and voice characteristics.
3. Record the confirmed corrections and outstanding details.
4. Prepare structured prompts for the two Amina clips using the now-verified character.
5. Continue with the counting and shapes scenarios.
