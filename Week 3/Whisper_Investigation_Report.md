# Whisper Investigation Report

**Project:** Week 3 — French Lesson 001: Letter A (Amina)  
**Date:** 2026-12-04 (investigation); updated 2026-12-05 with Tiny vs Base human verification  
**Scope:** Read-only investigation of the existing Week 3 project environment, followed by a local Tiny vs Base transcription comparison.  
**Constraints observed at investigation:** No packages installed, no models downloaded, no project files modified, and no paid APIs used.  
**Revision:** 2026-12-05 added the Tiny vs Base comparison and human-verification findings; sections 1–7 preserve the original investigation, and section 8 records the completed test.

## Summary

- FFmpeg and `ffprobe` are installed, but this FFmpeg build does not include the Whisper filter.
- OpenAI Whisper (`whisper`) and faster-whisper (`faster_whisper` / `ctranslate2`) are not installed in any available Python.
- Python 3.10.11 has a usable local ML base: PyTorch 2.11.0+cpu, Transformers 5.5.4, Hugging Face Hub 1.10.2, NumPy 1.26.4, and pydub. `WhisperForConditionalGeneration` and `WhisperProcessor` import successfully.
- No Whisper model is cached. The only Hugging Face model cache found is `unitary--toxic-bert`, which is unrelated.
- No audio/video reference files exist in the project folder or the repository clone; only images and documents are present.
- French is a supported language for Whisper/faster-whisper in principle, but the current environment cannot run transcription without an installed package and a downloaded model.
- The environment is CPU-only (no CUDA GPU). Small/medium Whisper models are feasible on CPU for short clips; larger models need more RAM and time.
- A 7.93-second Amina clip was tested with faster-whisper Tiny and Base. Human listening confirmed "Regardez l'avion. Avion commence par A." Base without VAD matched; Base with VAD heard "1"; Tiny was incorrect. Human verification PASS for this clip; accuracy remains preliminary (one clip).

## 1. What is already installed

| Item | Result |
|---|---|
| FFmpeg | Installed: `n9.0.1-11-ge47273f4d9-20260831` |
| `ffprobe` | Installed: same FFmpeg version |
| FFmpeg Whisper filter | Not available; build includes `--disable-whisper`, and `ffmpeg -filters` has no `whisper` entry |
| Python 3.14.9 (Hermes toolchain) | pip 26.2.2; no Whisper/faster-whisper/torch/transformers/numpy |
| Python 3.14.9 (default `python` venv) | No pip; no Whisper/faster-whisper/torch/transformers/numpy |
| Python 3.10.11 | torch 2.11.0+cpu, transformers 5.5.4, huggingface_hub 1.10.2, numpy 1.26.4, pydub; no Whisper/faster-whisper/ctranslate2 |
| Python 3.13.7 | numpy only; no Whisper/faster-whisper/torch/transformers |
| OpenAI Whisper package/CLI | Not installed |
| faster-whisper / CTranslate2 | Not installed |
| CUDA GPU | Not available: torch 2.11.0+cpu, `cuda.is_available()` is `False`, 0 devices |
| Hugging Face cache | Only `unitary--toxic-bert`; no Whisper model |
| Whisper model cache | Missing (`.cache/whisper` does not exist) |
| Speech/audio libraries | `speech_recognition`, `librosa`, `soundfile`, `whisper_timestamped`, `av`, and `moviepy` are not installed; `pydub` is present only in Python 3.10 |

## 2. What is missing

- `openai-whisper` / `whisper` package and CLI.
- `faster-whisper` and `ctranslate2`.
- A Whisper model download (`tiny`, `base`, `small`, `medium`, or `large`); no model is cached.
- A reference audio/video file for a transcription test.
- A GPU (optional; CPU-only is possible for small models, but slower).
- The FFmpeg Whisper filter is not available. FFmpeg is still useful for decoding and converting audio, but it does not perform speech recognition in this build.

## 3. Existing project media

- Project folder: 41 files, including 3 PNGs and 1 `.pyc`; no audio/video files.
- Repository clone: 111 files outside `.git`, including 48 PNGs, 34 Markdown files, 11 JSON files, 11 Python files, and 7 text files; no audio/video files.
- No `.wav`, `.mp3`, `.m4a`, `.aac`, `.flac`, `.ogg`, `.oga`, `.opus`, `.mp4`, `.m4v`, `.mov`, `.mkv`, `.avi`, or `.webm` files were found.
- The existing images are reference/screenshot material, not speech sources. There is no audio track to transcribe.
- **Revision note:** The 2026-12-04 inventory predates the later addition of the original Amina reference video and the extracted test WAV; see section 8.

## 4. French transcription feasibility

- OpenAI Whisper is multilingual and supports French. faster-whisper also supports French. The language itself is not a blocker.
- The blocker is the software/model stack: neither Whisper nor faster-whisper is installed, and no Whisper model is cached. As-is, French transcription cannot run.
- The closest existing path is Python 3.10 + PyTorch/Transformers. `WhisperForConditionalGeneration` and `WhisperProcessor` import successfully, so a Transformers-based Whisper ASR pipeline is technically available. It would require downloading a Whisper model (not done here, per instructions) and network access. No model has been loaded or tested, so end-to-end runtime performance is unverified.
- FFmpeg alone is not a transcription engine. This build lacks the Whisper filter; it can be used to extract/convert audio for a Whisper-based tool.

**Verdict:** French transcription is feasible in principle with Whisper/faster-whisper or a Transformers Whisper model, but not currently executable in the existing setup. A short reference clip and a model are the two missing inputs.

## 5. Hardware and installation requirements

- **FFmpeg:** already installed. No install required. `ffprobe` can inspect media; FFmpeg can extract/convert audio to WAV or another format if needed.
- **Python:** Python 3.10.11 is the most suitable existing interpreter for an ASR stack because it has torch/transformers/huggingface_hub/pydub. Python 3.14.9 and 3.13.7 do not have the relevant ML/ASR packages.
- **OpenAI Whisper route:** install `openai-whisper` in Python 3.10. It can reuse the existing CPU torch, though pip may add dependencies. FFmpeg is already available. Models must be downloaded; approximate sizes: tiny ~75 MB, base ~142 MB, small ~466 MB, medium ~1.5 GB, large ~2.9 GB. CPU-only works; larger models need more RAM and time. No GPU is detected.
- **faster-whisper route:** install `faster-whisper` in Python 3.10. It pulls CTranslate2 and related dependencies. It is designed for efficient CPU inference and does not require PyTorch, but the existing PyTorch is CPU-only. Models are downloaded from Hugging Face.
- **Transformers route:** no ASR package install is required because torch/transformers/huggingface_hub are already present; only a Whisper model download is needed. This is the least installation-heavy option, but it still requires a model and network access.
- **Disk:** allow several GB for a small/medium model, test audio, and transcripts; larger models need substantially more.
- **Windows:** the available Python installs are 3.10 and 3.13; use 3.10 for the ML stack. The existing FFmpeg is installed system-wide.

## 6. Recommended next step

1. Obtain a short French reference audio/video clip (10–30 seconds, clear speech). The project currently has none.
2. Choose one route:
   - **Least installation:** use the existing Python 3.10 Transformers stack and download a small Whisper model such as `openai/whisper-base` or `openai/whisper-small` (requires approval for the model download).
   - **Standalone CPU route:** install `faster-whisper` and use a small model; it is generally efficient on CPU and avoids adding PyTorch.
3. Run transcription on the short clip, inspect the French output, and only then test dialogue verification (for example, compare the transcript to the lesson script).
4. If accuracy is insufficient, move to a larger model or GPU access; start with `base`/`small` on short clips to validate the pipeline.

**Recommended:** Use the existing Python 3.10/Transformers path for the first model-download-only test, or `faster-whisper` if a standalone install is preferred. The immediate blockers are not French support or FFmpeg; they are the absence of a Whisper package/model and any reference audio/video file.

**Post-test recommendation (2026-12-05):** Use faster-whisper Base with VAD disabled for further testing. Base without VAD matched the human-confirmed dialogue; Base with VAD heard "1"; Tiny was incorrect. Whisper accuracy remains preliminary because only this one clip has been verified.

## 7. Verification status

- This report is based on read-only checks: tool/version commands, import checks, package metadata, file-system scans, and FFmpeg filter inspection.
- Original investigation (2026-12-04): no packages were installed, no models were downloaded, no project files were modified, and no paid APIs were used.
- Subsequent test (2026-12-05): faster-whisper 1.2.1 was installed in an isolated scratch venv; Tiny and Base models were downloaded; the original video, extracted WAV, and project files were not modified except this report. The original video and WAV hashes are unchanged.
- Human verification: PASS for the single tested clip; Whisper accuracy is preliminary.
- This report is the only new project file created by the investigation/update; the test venv, model cache, and temporary WAV remain outside the project.

## 8. Human verification and Tiny vs Base comparison (2026-12-05)

**Test input:** `Amina_pointing_at_chalkboard_af42fda4 (1).mp4` — 1,268,894 bytes, 7.93 seconds. The extracted 16 kHz mono WAV was 253,838 bytes.

**Human-confirmed dialogue:**

> "Regardez l'avion. Avion commence par A."

**Raw transcripts (not corrected):**

| System | VAD setting | Transcript |
|---|---|---|
| Tiny | Both settings produced the same text | `Regardez l'avion. Avion, comment se part ? Ah !` |
| Base | Enabled | `Regardez l'avion. Avion commence par 1.` |
| Base | Disabled | `Regardez l'avion. Avion commence par A.` |

**Findings:**

- **Tiny:** incorrect transcript; it did not match the human-confirmed dialogue.
- **Base with VAD:** recognized the final A as "1" instead of "A".
- **Base without VAD:** matched the human-confirmed dialogue exactly.
- **Human verification:** **PASS** for this clip.
- **Whisper accuracy:** **preliminary**; only one clip has been verified.
- **Recommended setting for further testing:** **Base, VAD disabled**.

**Integrity:** The original video and extracted WAV were not modified. Their SHA-256 values were rechecked after the test:

- Original video: 1,268,894 bytes; `0cc8d0b4f6b39b7b64fd870faeaba614bec5e3ae05520467acd810a049ee6239`
- Extracted WAV: 253,838 bytes; `05b30815a1b180362cfe4fa65396f52656cfbb7a62ecb3faf4b8376585a907fe`

The test used the existing Python 3.10.11 venv and did not install another model or modify project files. The venv, model cache, and temporary WAV remain outside the project.
