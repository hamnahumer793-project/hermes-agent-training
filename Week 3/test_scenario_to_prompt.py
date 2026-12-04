#!/usr/bin/env python3
"""Tests for scenario_to_prompt.py (read-only; no network, no submission)."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / "scenario_to_prompt.py"
PROJECT_JSON = ROOT / "JSON_V1_Week3.json"
EXTENDED_JSON = ROOT / "Additional_Scenarios_V1.json"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


class ScenarioToPromptTests(unittest.TestCase):
    def test_clip_001_packet_is_assembled(self):
        result = run("--json", str(PROJECT_JSON), "--clip", "CLIP_001")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("CLIP_001", result.stdout)
        self.assertIn("Bonjour les amis", result.stdout)
        self.assertIn("SUBMISSION GATE: CLOSED", result.stdout)

    def test_clip_002_keeps_airplane_in_scope(self):
        # CLIP_002 is the "A comme avion" clip, so the airplane is correct here;
        # only the duration correction applies.
        result = run("--json", str(PROJECT_JSON), "--clip", "CLIP_002")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Regardez l'avion", result.stdout)
        self.assertIn("Exact duration 8.0 seconds", result.stdout)
        self.assertNotIn("Letter A only", result.stdout)

    def test_clip_001_excludes_airplane_scope(self):
        result = run("--json", str(PROJECT_JSON), "--clip", "CLIP_001")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Letter A only", result.stdout)

    def test_extended_json_clip_003(self):
        result = run("--json", str(EXTENDED_JSON), "--clip", "CLIP_003")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Comptons ensemble", result.stdout)
        self.assertIn("UNRESOLVED FLOW ID", result.stdout)

    def test_unknown_clip_fails_cleanly(self):
        result = run("--json", str(PROJECT_JSON), "--clip", "CLIP_999")
        self.assertEqual(result.returncode, 2)
        self.assertIn("not found", result.stderr)

    def test_missing_file_fails_cleanly(self):
        result = run("--json", str(ROOT / "does_not_exist.json"), "--clip", "CLIP_001")
        self.assertEqual(result.returncode, 2)

    def test_never_claims_submission(self):
        for json_name, clip in (
            ("JSON_V1_Week3.json", "CLIP_001"),
            ("Additional_Scenarios_V1.json", "CLIP_004"),
        ):
            result = run("--json", str(ROOT / json_name), "--clip", clip)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotIn("submitted", result.stdout.lower().replace("submitted nothing", ""))
            self.assertIn("No Google Flow", result.stdout)

    def test_french_english_separation(self):
        result = run("--json", str(PROJECT_JSON), "--clip", "CLIP_001")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("French only", result.stdout)
        # No English dialogue line should appear as the spoken line.
        self.assertNotIn('"Hello"', result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)