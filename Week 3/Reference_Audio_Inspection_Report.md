# Reference Audio Inspection Report

**Project:** NAN Education – CP1 French Letter A (Week 3)
**Report date:** Tuesday, 1 December 2026
**Purpose:** Inspect the audio tracks of both reference videos and determine whether audio verification (dialogue extraction, language identification, pronunciation, voice characteristics) is possible.
**Scope:** Amina reference video and Chalk Girl reference video.

> **Historical audio-inspection notice:** This report was written before Whisper transcription and human dialogue verification. Its "no STT" finding is historical. Current evidence: `Whisper_Investigation_Report.md` (human-confirmed dialogue and language) and `Video_QA_Checklist.md` (current 14-item QA: 10 PASS / 4 NOT VERIFIED or PENDING; duration 7.930 s PASS within ±0.10 s). The audio-track accessibility findings remain valid.

---

## 1. Audio Track Accessibility — Verified

| Item | Amina reference video | Chalk Girl reference video |
|---|---|---|
| File | `Amina_pointing_at_chalkboard_af42fda4 (1).mp4` | `Girl_pointing_at_chalkboard_d23d43fa.mp4` |
| Video codec | H.264 (h264) | H.264 (h264) |
| Audio codec | AAC (mp4a) | AAC (mp4a) |
| Audio sample rate | 48 000 Hz | 48 000 Hz |
| Audio channels | 2 (stereo) | 2 (stereo) |
| Audio duration | 7.93 s | 7.93 s |
| Audio present | ✅ Yes (non-silent, speech-level level) | ✅ Yes (non-silent, speech-level level) |

**Conclusion:** Both reference videos have accessible, non-silent audio tracks. The audio duration (7.93 s) matches the video duration for each clip.

---

## 2. Speech-Recognition Availability — NOT AVAILABLE

**Check performed:** Looked for speech-to-text (STT) tooling on the host and installed Python packages.

| Tool / Package | Status |
|---|---|
| whisper / faster_whisper | Not installed |
| vosk | Not installed |
| deepspeech | Not installed |
| pocketsphinx | Not installed |
| `speech_recognition` | Not installed |
| torch | Not installed |
| transformers | Not installed |
| pydub | Not installed |
| librosa | Not installed |
| soundfile | Not installed |

**Conclusion:** No speech-recognition (STT) tooling is available in this environment. Speech recognition is **NOT available**.

---

## 3. Dialogue Extraction — NOT POSSIBLE

Because no speech-recognition tool is installed, **spoken dialogue could not be extracted or transcribed** from either video.

No audio transcription, no word/phrase extraction, and no speech-to-text output is available. Therefore, the following remain **pending**:

- Exact spoken dialogue (language, wording, punctuation) from the audio track.
- Whether the dialogue matches the corresponding JSON V1 dialogue text.
- Any differences between spoken dialogue and the JSON V1 dialogue.

**No dialogue was guessed or invented.** All dialogue-related items are recorded as pending due to the unavailability of speech recognition.

---

## 4. Language Identification — PENDING

The language spoken in each reference video could **not be identified**, because:
- No speech-recognition engine is available.
- No language detection tool is available.

The JSON V1 scenario documents the project language as **French (fr-FR)** and the expected dialogue is written in French. However, **actual audio language verification has not been performed.**

---

## 5. Pronunciation and Voice Characteristics — PENDING

Pronunciation and voice characteristics (e.g., accent, tone, clarity, speaker identity) could **not be recorded**, because:
- No speech-recognition or audio-analysis tooling is available.
- No audio annotation/labeling tool is available.

No pronunciation or voice-characteristic details could be verified. These are recorded as **pending**.

---

## 6. Comparison with JSON V1 — NOT PERFORMED (Pending)

The following JSON V1 dialogue text was identified for the two reference clips:

| Clip | JSON V1 dialogue (fr-FR) |
|---|---|
| Amina — `SCENE_001 / CLIP_001` | "Bonjour les amis ! Aujourd'hui, nous allons apprendre la lettre A." |
| Amina — `SCENE_002 / CLIP_002` | "Regardez l'avion. Avion commence par A." |

**Comparison result:** The spoken dialogue in the audio tracks could not be compared with these JSON V1 texts because speech recognition is unavailable. A direct, evidence-based comparison is **not possible** and has **not been performed**.

**No claimed differences or matches** are recorded for the dialogue, because the audio was not transcribed. Any statement about audio dialogue would be a guess and is therefore excluded.

---

## 7. Objective Audio Content Findings (Acknowledged Findings)

The following objective audio measurements were performed (no speech transcription):

| Measurement | Amina | Chalk Girl |
|---|---|---|
| Mean volume | -21.5 dB | -23.5 dB |
| Max volume | -0.4 dB | -4.7 dB |
| Signal present | ✅ Yes | ✅ Yes |
| Non-silent | ✅ Yes | ✅ Yes |

**Interpretation:** Both audio tracks contain audible speech-level content (means in the -20 to -25 dB range with peaks near 0 dB are consistent with a person speaking). The tracks are not empty or silent.

**Limitation:** Volume/amplitude measurements confirm the presence and loudness of audio but **cannot** determine what was said, the language, pronunciation, or voice identity.

---

## 8. Summary of Findings

| Check | Amina | Chalk Girl |
|---|---|---|
| Audio track accessible | ✅ Yes | ✅ Yes |
| Audio non-silent / audible | ✅ Yes | ✅ Yes |
| Speech-recognition available | ❌ No | ❌ No |
| Dialogue extracted | ❌ Pending | ❌ Pending |
| Language identified | ❌ Pending | ❌ Pending |
| Pronunciation recorded | ❌ Pending | ❌ Pending |
| Voice characteristics recorded | ❌ Pending | ❌ Pending |
| Compared with JSON V1 | ❌ Not performed (pending) | ❌ Not performed (pending) |
| Differences identified | ❌ Not performed | ❌ Not performed |

---

## 9. Conclusions and Limitations

- **Audio tracks are accessible** in both reference videos, with clear, non-silent audio content matching the 7.93 s video duration.
- **Speech recognition is not available** in this environment (no STT tooling installed).
- Consequently, **dialogue extraction, language identification, pronunciation, voice characteristics, and JSON V1 dialogue comparison could not be performed**.
- All dialogue, language, pronunciation, and voice-characteristics items remain **PENDING** and must not be treated as verified.
- This report documents **what was checked** (audio accessibility and content) and **what remains unavailable** (transcription and audio analysis).

---

## 10. Required Next Steps

1. Install or provide a speech-recognition tool (e.g., Whisper, Vosk, or `speech_recognition`) to transcribe the reference audio.
2. Once STT is available, re-run this inspection to extract dialogue, identify language, and compare with JSON V1.
3. For voice-characteristic analysis, provide a speaker-id or voice-proxy tool.

---

_By: Hermes Agent | Week 3 Education Project | Audio inspection (no STT available)_
