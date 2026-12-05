# Reference Dialogue Transcription Report

**Project:** NAN Education – CP1 French Letter A (Week 3)
**Report date:** Tuesday, 1 December 2026
**Reference videos:** Amina clip and Chalk Girl clip
**Status:** Audio transcription **NOT performed** — no suitable local/built-in Windows speech-to-text tool is available.

> **Historical dialogue-transcription notice:** This report records the pre-Whisper state: no STT was available at the time. Current evidence: `Whisper_Investigation_Report.md` (human-confirmed dialogue and language) and `Video_QA_Checklist.md` (current 14-item QA: 10 PASS / 4 NOT VERIFIED or PENDING; duration 7.930 s PASS within ±0.10 s). The report's audio-track accessibility findings remain valid; its "no dialogue transcribed" statement is historical, not the current dialogue-verification result.

---

## 1. Summary

**Result: Speech could NOT be transcribed from either reference video.**

Audio tracks are **accessible** (non-silent, 48 kHz, stereo, 7.93 s), but the environment has **no local speech-to-text (STT) tool** and no built-in Windows capability that can convert spoken audio from a media file into text. Therefore:

- No dialogue was transcribed.
- No timestamps could be populated (there is no transcribed feedback to anchor them to).
- No dialogue was guessed or invented.

---

## 2. Audio track accessibility (verified)

Both reference videos have **readable, non-silent audio tracks**. This was verified using `ffprobe` and a volume measurement (`ffmpeg volumedetect`):

| Property | Amina reference video | Chalk Girl reference video |
|---|---|---|
| Audio codec | AAC (mp4a) | AAC (mp4a) |
| Sample rate | 48 000 Hz | 48 000 Hz |
| Channels | 2 (stereo) | 2 (stereo) |
| Audio duration | 7.93 s | 7.93 s |
| Mean volume | −21.5 dB | −23.5 dB |
| Max volume | −0.4 dB | −4.7 dB |
| Signal present | ✅ Yes | ✅ Yes |

**Interpretation:** the audio is present and at a speech-like loudness level. **Audio accessibility is NOT the limitation** — the limitation is the absence of any speech-recognition software to interpret the audio.

---

## 3. Local/built-in tools checked

The following already-installed and built-in Windows/local tools were investigated for speech-to-text capability:

| Tool / surface | Tool type | Speech-to-text capability | Result |
|---|---|---|---|
| ffmpeg / ffprobe | Local, installed | **No STT filter** (only `speech normalizer` and an RNN noise-reduction filter). No recognition-engine interface. | ❌ Not available |
| Windows PowerShell 5.1 | Built-in | Only `Start-Transcript` / `Stop-Transcript` (session logging to file). **No speech-recognition or audio STT cmdlets.** | ❌ Not available |
| Windows Speech Recognition (WSR) | Built-in | Interactive, microphone-based dictation for the currently logged-in user. Requires a trained speech profile and real-time mic input. **Not a file-to-text transcription CLI tool** and not scriptable for offline media files. | ❌ Not applicable |
| Windows Media Player / Sound Recorder | Built-in | Playback and recording only. No transcription. | ❌ Not applicable |

### Local binary/library search
- Searched the Hermes tool directories for speech/Whisper/Vosk/ASR binaries: **none found**.
- Searched the Python environment for STT packages (`whisper`, `faster_whisper`, `vosk`, `speech_recognition`, `pocketsphinx`, `torch`, `transformers`, `librosa`, `soundfile`): **none installed**.

---

## 4. External / paid options — excluded by requirement

The user's requirements prohibit installing software and using paid services, and also prohibit uploading videos to external services. Two possible speech-to-text paths were considered and **rejected**:

| Option | Why excluded |
|---|---|
| Google Cloud Speech-to-Text (the `googleapiclient`/`speech` client surface visible in the Hermes environment) | **External paid API.** Requires authenticating with Google credentials and **uploading audio from the reference videos to Google's servers** — explicitly prohibited by the user. Not installed in this environment anyway. |
| Downloading/install an STT engine (Whisper, Vosk, etc.) | **Requires software installation** — explicitly prohibited by the user. |

---

## 5. Why transcription cannot be done in this environment

**Exact limitation:**

1. **No speech-recognition engine is installed** — no Whisper, Vosk, DeepSpeech, pocketsphinx, or `speech_recognition` Python bindings, and no ASR binary on PATH.
2. **ffmpeg (the only audio/video tooling present) has no speech-to-text filter.** It can only normalise audio amplitude, apply noise reduction, or cut/merge media. It contains **no recognition engine** and **cannot output transcribed text**.
3. **Windows has no built-in offline file-to-text speech-to-text tool.** The built-in speech surface (Windows Speech Recognition) is an interactive, microphone-driven dictation/profile tool, not a transcription utility that reads an MP4/AAC file from the command line.
4. **The only speech-recognition client surface available in the environment (Google Cloud Speech-to-Text libraries) is a paid external API requiring voice upload to Google servers**, which the user has explicitly prohibited.

Because of these points, the environment is **not capable of performing speech recognition**, and the task cannot be completed as specified.

---

## 6. What IS resolved vs. what remains open

### Resolved
- ✅ Both reference videos have **readable, non-silent audio tracks** (AAC, 48 kHz, stereo, 7.93 s).
- ❌ **Stated limitation:** no speech-to-text tooling is available, so **no dialogue was transcribed**.

### Not resolvable here (open)
- Exact dialogue text, language, pronunciation, and voice characteristics **cannot be verified** without speech recognition.
- Any claim about spoken content would be a guess and is therefore **excluded**.

---

## 7. Recommended next step (only if the user approves)

If the user approves, speech transcription could be performed by:
- Installing an offline STT engine (e.g., Whisper/Vosk) — **requires software installation**, which the user has not permitted;
- or enabling/uploading to a speech-to-text API — **requires paid external service access and video upload**, which the user has not permitted.

Neither path is active at this time.

---

## 8. Result summary

| Check | Amina | Chalk Girl |
|---|---|---|
| Audio track accessible | ✅ Yes | ✅ Yes |
| Audio non-silent | ✅ Yes | ✅ Yes |
| Speech-recognition tool installed | ❌ No | ❌ No |
| Dialogue transcribed | ❌ Not possible | ❌ Not possible |
| Timestamps of dialogue | ❌ Cannot be determined | ❌ Cannot be determined |
| Language identified | ❌ Cannot be determined | ❌ Cannot be determined |
| Pronunciation/voice recorded | ❌ Cannot be determined | ❌ Cannot be determined |

**Bottom line:** The videos' audio is intact, but **no transcription tool is available in this environment**. Speech-to-text must be performed by a separate tool, extension, or human listener. This report records that the transcription task could not be completed and never guessed or invented dialogue.

---

_By: Hermes Agent | Week 3 Education Project | Reference Dialogue Transcription (no STT tool available)_
