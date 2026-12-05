"""Focused tests for the read-only video_envelope technical check."""

from __future__ import annotations

import dataclasses
import unittest
from pathlib import Path

from video_envelope import (
    FAIL,
    NOT_VERIFIED,
    PASS,
    REFERENCE_VIDEOS,
    check_reference_videos,
    check_video,
)


def _find(video, check_name):
    return next(check for check in video.checks if check.check == check_name)


class VideoEnvelopeTests(unittest.TestCase):
    def test_reference_videos_all_checks_pass(self):
        videos = check_reference_videos()
        self.assertEqual(len(videos), 2)
        for video in videos:
            with self.subTest(video=video.name):
                self.assertTrue(video.all_pass, video)
                self.assertEqual(video.non_pass_count, 0, video)

    def test_both_videos_have_expected_check_set(self):
        expected = {
            "File existence",
            "Size",
            "SHA-256",
            "Container",
            "Video codec",
            "Resolution",
            "Frame rate",
            "Frame count",
            "Duration vs JSON target",
            "Audio presence",
            "Audio codec",
            "Audio sample rate",
            "Audio channel count",
        }
        for video in check_reference_videos():
            with self.subTest(video=video.name):
                self.assertEqual({check.check for check in video.checks}, expected)

    def test_reference_duration_is_within_tolerance(self):
        video = next(
            item for item in check_reference_videos()
            if item.name == "Amina reference"
        )
        duration = _find(video, "Duration vs JSON target")
        self.assertEqual(duration.status, PASS)
        self.assertIn("7.930", duration.measured)
        self.assertIn("-0.070", duration.measured)

    def test_duration_tolerance_rejects_outside_range(self):
        spec = dataclasses.replace(REFERENCE_VIDEOS[0], expected_duration=7.80)
        video = check_video(spec)
        duration = _find(video, "Duration vs JSON target")
        self.assertEqual(duration.status, FAIL)

    def test_wrong_expected_sha256_fails(self):
        spec = dataclasses.replace(
            REFERENCE_VIDEOS[0], expected_sha256="0" * 64
        )
        video = check_video(spec)
        self.assertEqual(_find(video, "SHA-256").status, FAIL)

    def test_wrong_expected_size_fails(self):
        spec = dataclasses.replace(REFERENCE_VIDEOS[0], expected_size=1)
        video = check_video(spec)
        self.assertEqual(_find(video, "Size").status, FAIL)

    def test_missing_path_is_fail_with_unverified_technical_checks(self):
        missing = Path(__file__).resolve().with_name(
            "definitely_missing_video_envelope_test.mp4"
        )
        spec = dataclasses.replace(REFERENCE_VIDEOS[0], path=missing)
        video = check_video(spec)
        self.assertEqual(video.checks[0].check, "File existence")
        self.assertEqual(video.checks[0].status, FAIL)
        self.assertTrue(
            all(check.status == NOT_VERIFIED for check in video.checks[1:])
        )
        self.assertIn("not found", video.note.lower())


if __name__ == "__main__":
    unittest.main()
