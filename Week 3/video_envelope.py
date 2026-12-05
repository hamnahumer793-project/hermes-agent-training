"""Read-only FFprobe technical-envelope checks for the Week 3 reference videos.

This module is intentionally library-only: it has no CLI and does not write
files. The existing validator calls check_reference_videos() and prints the
results. All operations open the media files for reading only.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

PASS = "PASS"
FAIL = "FAIL"
NOT_VERIFIED = "NOT VERIFIED"

PROJECT_DIR = Path(__file__).resolve().parent


@dataclass(frozen=True)
class VideoSpec:
    name: str
    path: Path
    expected_size: int
    expected_sha256: str
    expected_duration: float = 8.0
    duration_tolerance: float = 0.10
    expected_resolution: tuple[int, int] = (1280, 720)
    expected_frame_rate: float = 24.0
    expected_frame_count: int = 190
    expected_sample_rate: int = 48000
    expected_channels: int = 2
    expected_video_codec: str = "h264"
    expected_audio_codec: str = "aac"


@dataclass(frozen=True)
class CheckResult:
    check: str
    status: str
    measured: str
    expected: str


@dataclass(frozen=True)
class VideoResult:
    name: str
    path: Path
    checks: tuple[CheckResult, ...]
    note: str = ""

    @property
    def all_pass(self) -> bool:
        return all(check.status == PASS for check in self.checks)

    @property
    def non_pass_count(self) -> int:
        return sum(1 for check in self.checks if check.status != PASS)


REFERENCE_VIDEOS = (
    VideoSpec(
        name="Amina reference",
        path=PROJECT_DIR / "Amina_pointing_at_chalkboard_af42fda4 (1).mp4",
        expected_size=1_268_894,
        expected_sha256=(
            "0cc8d0b4f6b39b7b64fd870faeaba614bec5e3ae05520467acd810a049ee6239"
        ),
    ),
    VideoSpec(
        name="Chalk Girl reference",
        path=PROJECT_DIR / "Girl_pointing_at_chalkboard_d23d43fa.mp4",
        expected_size=2_093_271,
        expected_sha256=(
            "182c160e992ec465b2de0936ba5f14b8d1cf32a1967ab5e66e6f7df272cc29df"
        ),
    ),
)

CONTAINER_EXPECTED = "MP4 (mov,mp4,m4a,3gp,3g2,mj2)"
DURATION_EXPECTED = "8.00 s ±0.10 s"


def _check(check: str, status: str, measured: object, expected: object) -> CheckResult:
    return CheckResult(check, status, str(measured), str(expected))


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _run_ffprobe(path: Path) -> dict:
    executable = shutil.which("ffprobe")
    if not executable:
        raise RuntimeError("ffprobe not found on PATH")

    command = [
        executable,
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        "-count_frames",
        str(path),
    ]
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if completed.returncode != 0:
        detail = completed.stderr.strip() or f"ffprobe exited with {completed.returncode}"
        raise RuntimeError(detail)
    return json.loads(completed.stdout)


def _parse_rate(value: object) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if text in {"", "0/0", "N/A"}:
        return None
    try:
        if "/" in text:
            numerator, denominator = text.split("/", 1)
            denominator_float = float(denominator)
            if denominator_float == 0:
                return None
            return float(numerator) / denominator_float
        return float(text)
    except (TypeError, ValueError):
        return None


def _first_stream(data: dict, codec_type: str) -> dict | None:
    for stream in data.get("streams", []):
        if stream.get("codec_type") == codec_type:
            return stream
    return None


def _audio_streams(data: dict) -> list[dict]:
    return [
        stream
        for stream in data.get("streams", [])
        if stream.get("codec_type") == "audio"
    ]


def _unverified_technical_checks(spec: VideoSpec) -> tuple[CheckResult, ...]:
    return (
        _check("Container", NOT_VERIFIED, "not measured", CONTAINER_EXPECTED),
        _check("Video codec", NOT_VERIFIED, "not measured", spec.expected_video_codec),
        _check(
            "Resolution",
            NOT_VERIFIED,
            "not measured",
            f"{spec.expected_resolution[0]}x{spec.expected_resolution[1]}",
        ),
        _check(
            "Frame rate",
            NOT_VERIFIED,
            "not measured",
            f"{spec.expected_frame_rate:g} fps",
        ),
        _check(
            "Frame count",
            NOT_VERIFIED,
            "not measured",
            str(spec.expected_frame_count),
        ),
        _check(
            "Duration vs JSON target",
            NOT_VERIFIED,
            "not measured",
            DURATION_EXPECTED,
        ),
        _check(
            "Audio presence",
            NOT_VERIFIED,
            "not measured",
            "at least one audio stream",
        ),
        _check("Audio codec", NOT_VERIFIED, "not measured", spec.expected_audio_codec),
        _check(
            "Audio sample rate",
            NOT_VERIFIED,
            "not measured",
            f"{spec.expected_sample_rate} Hz",
        ),
        _check(
            "Audio channel count",
            NOT_VERIFIED,
            "not measured",
            str(spec.expected_channels),
        ),
    )


def check_video(spec: VideoSpec) -> VideoResult:
    checks: list[CheckResult] = []

    exists = spec.path.is_file()
    checks.append(
        _check(
            "File existence",
            PASS if exists else FAIL,
            "present" if exists else "absent",
            "present",
        )
    )

    if not exists:
        checks.extend(
            (
                _check(
                    "Size",
                    NOT_VERIFIED,
                    "not measured",
                    f"{spec.expected_size} bytes",
                ),
                _check(
                    "SHA-256",
                    NOT_VERIFIED,
                    "not measured",
                    spec.expected_sha256,
                ),
            )
        )
        checks.extend(_unverified_technical_checks(spec))
        return VideoResult(
            spec.name,
            spec.path,
            tuple(checks),
            note="File not found; size/SHA-256 and technical checks are NOT VERIFIED.",
        )

    try:
        actual_size = spec.path.stat().st_size
        checks.append(
            _check(
                "Size",
                PASS if actual_size == spec.expected_size else FAIL,
                f"{actual_size} bytes",
                f"{spec.expected_size} bytes",
            )
        )
    except OSError as exc:
        checks.append(
            _check(
                "Size",
                NOT_VERIFIED,
                f"error: {exc}",
                f"{spec.expected_size} bytes",
            )
        )

    try:
        digest = _sha256(spec.path)
        checks.append(
            _check(
                "SHA-256",
                PASS if digest == spec.expected_sha256 else FAIL,
                digest,
                spec.expected_sha256,
            )
        )
    except OSError as exc:
        checks.append(
            _check(
                "SHA-256",
                NOT_VERIFIED,
                f"error: {exc}",
                spec.expected_sha256,
            )
        )

    try:
        data = _run_ffprobe(spec.path)
    except Exception as exc:
        checks.extend(_unverified_technical_checks(spec))
        return VideoResult(
            spec.name,
            spec.path,
            tuple(checks),
            note=f"ffprobe failed: {exc}",
        )

    format_info = data.get("format") or {}
    format_name = format_info.get("format_name") or ""
    checks.append(
        _check(
            "Container",
            PASS if "mp4" in format_name.lower() else FAIL,
            format_name or "not reported",
            CONTAINER_EXPECTED,
        )
    )

    video_stream = _first_stream(data, "video")
    if video_stream is None:
        checks.extend(
            (
                _check(
                    "Video codec",
                    NOT_VERIFIED,
                    "no video stream",
                    spec.expected_video_codec,
                ),
                _check(
                    "Resolution",
                    NOT_VERIFIED,
                    "no video stream",
                    f"{spec.expected_resolution[0]}x{spec.expected_resolution[1]}",
                ),
                _check(
                    "Frame rate",
                    NOT_VERIFIED,
                    "no video stream",
                    f"{spec.expected_frame_rate:g} fps",
                ),
                _check(
                    "Frame count",
                    NOT_VERIFIED,
                    "no video stream",
                    str(spec.expected_frame_count),
                ),
            )
        )
    else:
        video_codec = video_stream.get("codec_name") or ""
        checks.append(
            _check(
                "Video codec",
                PASS if video_codec == spec.expected_video_codec else FAIL,
                video_codec or "not reported",
                spec.expected_video_codec,
            )
        )

        width = video_stream.get("width")
        height = video_stream.get("height")
        if isinstance(width, int) and isinstance(height, int):
            measured_resolution = f"{width}x{height}"
        else:
            measured_resolution = "not reported"
        expected_resolution = (
            f"{spec.expected_resolution[0]}x{spec.expected_resolution[1]}"
        )
        checks.append(
            _check(
                "Resolution",
                PASS if measured_resolution == expected_resolution else FAIL,
                measured_resolution,
                expected_resolution,
            )
        )

        rate = _parse_rate(
            video_stream.get("r_frame_rate")
            or video_stream.get("avg_frame_rate")
        )
        if rate is None:
            checks.append(
                _check(
                    "Frame rate",
                    NOT_VERIFIED,
                    "not reported",
                    f"{spec.expected_frame_rate:g} fps",
                )
            )
        else:
            frame_rate_ok = math.isclose(
                rate,
                spec.expected_frame_rate,
                rel_tol=0,
                abs_tol=0.01,
            )
            checks.append(
                _check(
                    "Frame rate",
                    PASS if frame_rate_ok else FAIL,
                    f"{rate:g} fps",
                    f"{spec.expected_frame_rate:g} fps",
                )
            )

        frame_count_raw = video_stream.get("nb_read_frames") or video_stream.get(
            "nb_frames"
        )
        if frame_count_raw in (None, "", "N/A"):
            checks.append(
                _check(
                    "Frame count",
                    NOT_VERIFIED,
                    "not reported",
                    str(spec.expected_frame_count),
                )
            )
        else:
            try:
                frame_count = int(frame_count_raw)
            except (TypeError, ValueError):
                checks.append(
                    _check(
                        "Frame count",
                        NOT_VERIFIED,
                        str(frame_count_raw),
                        str(spec.expected_frame_count),
                    )
                )
            else:
                checks.append(
                    _check(
                        "Frame count",
                        PASS
                        if frame_count == spec.expected_frame_count
                        else FAIL,
                        str(frame_count),
                        str(spec.expected_frame_count),
                    )
                )

    duration_raw = format_info.get("duration")
    if duration_raw is None and video_stream is not None:
        duration_raw = video_stream.get("duration")
    if duration_raw in (None, "", "N/A"):
        checks.append(
            _check(
                "Duration vs JSON target",
                NOT_VERIFIED,
                "not reported",
                DURATION_EXPECTED,
            )
        )
    else:
        try:
            duration = float(duration_raw)
        except (TypeError, ValueError):
            checks.append(
                _check(
                    "Duration vs JSON target",
                    NOT_VERIFIED,
                    str(duration_raw),
                    DURATION_EXPECTED,
                )
            )
        else:
            delta = duration - spec.expected_duration
            checks.append(
                _check(
                    "Duration vs JSON target",
                    PASS if abs(delta) <= spec.duration_tolerance else FAIL,
                    f"{duration:.3f} s (delta {delta:+.3f} s)",
                    DURATION_EXPECTED,
                )
            )

    audio_streams = _audio_streams(data)
    checks.append(
        _check(
            "Audio presence",
            PASS if audio_streams else FAIL,
            f"{len(audio_streams)} stream(s)",
            "at least one audio stream",
        )
    )

    if audio_streams:
        audio_stream = audio_streams[0]
        audio_codec = audio_stream.get("codec_name") or ""
        checks.append(
            _check(
                "Audio codec",
                PASS if audio_codec == spec.expected_audio_codec else FAIL,
                audio_codec or "not reported",
                spec.expected_audio_codec,
            )
        )

        sample_rate = audio_stream.get("sample_rate")
        if sample_rate in (None, "", "N/A"):
            checks.append(
                _check(
                    "Audio sample rate",
                    NOT_VERIFIED,
                    "not reported",
                    f"{spec.expected_sample_rate} Hz",
                )
            )
        else:
            try:
                measured_sample_rate = int(sample_rate)
            except (TypeError, ValueError):
                checks.append(
                    _check(
                        "Audio sample rate",
                        NOT_VERIFIED,
                        str(sample_rate),
                        f"{spec.expected_sample_rate} Hz",
                    )
                )
            else:
                checks.append(
                    _check(
                        "Audio sample rate",
                        PASS
                        if measured_sample_rate == spec.expected_sample_rate
                        else FAIL,
                        f"{measured_sample_rate} Hz",
                        f"{spec.expected_sample_rate} Hz",
                    )
                )

        channels = audio_stream.get("channels")
        if channels in (None, "", "N/A"):
            checks.append(
                _check(
                    "Audio channel count",
                    NOT_VERIFIED,
                    "not reported",
                    str(spec.expected_channels),
                )
            )
        else:
            try:
                measured_channels = int(channels)
            except (TypeError, ValueError):
                checks.append(
                    _check(
                        "Audio channel count",
                        NOT_VERIFIED,
                        str(channels),
                        str(spec.expected_channels),
                    )
                )
            else:
                checks.append(
                    _check(
                        "Audio channel count",
                        PASS
                        if measured_channels == spec.expected_channels
                        else FAIL,
                        str(measured_channels),
                        str(spec.expected_channels),
                    )
                )
    else:
        checks.extend(
            (
                _check(
                    "Audio codec",
                    NOT_VERIFIED,
                    "no audio stream",
                    spec.expected_audio_codec,
                ),
                _check(
                    "Audio sample rate",
                    NOT_VERIFIED,
                    "no audio stream",
                    f"{spec.expected_sample_rate} Hz",
                ),
                _check(
                    "Audio channel count",
                    NOT_VERIFIED,
                    "no audio stream",
                    str(spec.expected_channels),
                ),
            )
        )

    return VideoResult(spec.name, spec.path, tuple(checks))


def check_reference_videos() -> tuple[VideoResult, ...]:
    return tuple(check_video(spec) for spec in REFERENCE_VIDEOS)
