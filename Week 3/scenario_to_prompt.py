#!/usr/bin/env python3
"""
scenario_to_prompt.py -- read-only JSON V1 -> Google Flow prompt demonstrator.

This tool demonstrates the *supported* part of the Week 3 workflow:
    JSON V1 scenario  ->  validation  ->  prompt assembly  ->  SUBMISSION GATE

It performs NO network call, NO submission, NO generation and spends nothing.
The submission step is hard-blocked on purpose: no Google Flow / video API
integration exists in this environment, so there is nothing to submit to.

Usage:
    python3 scenario_to_prompt.py --json JSON_V1_Week3.json --clip CLIP_001
    python3 scenario_to_prompt.py --json Additional_Scenarios_V1.json --clip CLIP_003

Exit codes:
    0  prompt assembled successfully (still NOT submitted)
    2  invalid input / clip not found / missing required field
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ID = "NAN_EDUCATION"
REQUIRED_SECTIONS = (
    "project",
    "generation_settings",
    "characters",
    "locations",
    "scenes",
    "quality_control",
    "post_production",
)
REQUIRED_PROJECT_FIELDS = ("id", "grade", "subject", "lesson_id", "title", "language")

# Prompt corrections carried from Week3_Clip_QA_Dry_Run_Assessment.md.
# These are PROPOSED corrections for generated clips, applied here so the
# demonstration shows the full path: finding -> prompt correction -> prompt.
# They are not claims that any generated clip has been regenerated.
QA_CORRECTIONS = {
    "CLIP_001": [
        "Exact duration 8.0 seconds; hold the final framing for the full duration. Do not end early.",
        "Letter A only. Do not include an airplane or any other A-word illustration in this clip.",
        "Turn to the chalkboard and point to the letter A within the first second.",
    ],
    "CLIP_002": [
        "Exact duration 8.0 seconds; hold the final framing for the full duration. Do not end early.",
    ],
}

UNRESOLVED_ID_WARNING = (
    "UNRESOLVED FLOW ID: {field} is null for {who}. The prompt is assembled, but "
    "generation cannot be performed until a real Flow entity/voice ID is supplied. "
    "No placeholder ID has been invented."
)


def fail(message: str) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return 2


def load_json(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"scenario file not found: {path}")
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate(doc: dict) -> list[str]:
    """Return a list of blocking errors. Warnings are returned separately."""
    errors: list[str] = []

    missing = [section for section in REQUIRED_SECTIONS if section not in doc]
    if missing:
        errors.append(f"missing required top-level sections: {', '.join(missing)}")
        return errors

    project = doc["project"]
    missing_fields = [f for f in REQUIRED_PROJECT_FIELDS if not project.get(f)]
    if missing_fields:
        errors.append(f"project missing required fields: {', '.join(missing_fields)}")

    if not isinstance(doc["scenes"], list) or not doc["scenes"]:
        errors.append("scenes must be a non-empty list")

    for section in ("characters", "locations"):
        if not isinstance(doc[section], list) or not doc[section]:
            errors.append(f"{section} must be a non-empty list")

    return errors


def collect(doc: dict) -> tuple[list[dict], list[dict], dict[str, dict], dict[str, dict]]:
    characters = {c["id"]: c for c in doc["characters"]}
    locations = {l["id"]: l for l in doc["locations"]}
    clips: dict[str, dict] = {}
    scene_index: dict[str, str] = {}
    for scene in doc["scenes"]:
        for clip in scene.get("clips", []):
            clips[clip["id"]] = clip
            scene_index[clip["id"]] = scene["id"]
    return clips, scene_index, characters, locations


def resolve(doc: dict, clip_id: str):
    clips, scene_index, characters, locations = collect(doc)
    if clip_id not in clips:
        available = ", ".join(sorted(clips))
        return None, None, None, None, (
            f"clip '{clip_id}' not found. Available clips: {available}"
        )

    clip = clips[clip_id]
    scene_id = scene_index[clip_id]
    scene = next(s for s in doc["scenes"] if s["id"] == scene_id)

    for character_id in clip.get("character_ids", []):
        if character_id not in characters:
            return None, None, None, None, (
                f"clip references unknown character_id '{character_id}'"
            )

    # In JSON V1 the location belongs to the scene, not the clip.
    location_id = scene.get("location_id")
    if location_id not in locations:
        return None, None, None, None, (
            f"scene {scene_id} references unknown location_id '{location_id}'"
        )

    refs = {"characters": characters, "locations": locations, "location_id": location_id}
    return clip, scene_id, refs, location_id, None


def unresolved_ids(doc: dict, clip: dict, refs: dict) -> list[str]:
    """Report null Flow entity/voice IDs without inventing values."""
    warnings: list[str] = []
    for character_id in clip.get("character_ids", []):
        character = refs["characters"].get(character_id, {})
        if character.get("flow_entity_id") is None:
            warnings.append(
                UNRESOLVED_ID_WARNING.format(
                    field="flow_entity_id", who=f"character {character_id} ({character.get('name', '?')})"
                )
            )
        for language, voice in (character.get("voices") or {}).items():
            if isinstance(voice, dict) and voice.get("flow_voice_id") is None:
                warnings.append(
                    UNRESOLVED_ID_WARNING.format(
                        field="flow_voice_id",
                        who=f"voice {voice.get('name', language)} ({language})",
                    )
                )
    return warnings


def build_prompt(doc: dict, clip: dict, scene_id: str, refs: dict, clip_id: str) -> str:
    project = doc["project"]
    settings = doc["generation_settings"]
    character = refs["characters"][clip["character_ids"][0]]
    location = refs["locations"][refs["location_id"]]
    dialogue = clip["dialogue"]

    lines: list[str] = []
    lines.append("=" * 78)
    lines.append(f"GOOGLE FLOW PROMPT PACKET — {clip_id} — {project['title']}")
    lines.append("=" * 78)
    lines.append(f"Project          : {project['id']} / {project['lesson_id']} ({project['grade']}, {project['subject']})")
    lines.append(f"Scene / clip     : {scene_id} / {clip_id}")
    lines.append(f"Provider         : {settings.get('provider')}")
    lines.append(f"Video model      : {settings.get('video_model')}")
    lines.append(f"Aspect ratio     : {settings.get('aspect_ratio')}")
    lines.append(f"Target length    : {clip.get('duration_seconds')} s")
    lines.append(f"Target resolution: {settings.get('target_resolution')}")
    lines.append(f"Visual style     : {settings.get('visual_style')}")
    lines.append("")

    lines.append("-" * 78)
    lines.append("SCENE")
    lines.append("-" * 78)
    lines.append(f"Setting  : {location.get('description', location.get('name'))}")
    lines.append("")

    lines.append("-" * 78)
    lines.append("CHARACTER")
    lines.append("-" * 78)
    appearance = character.get("appearance", {})
    lines.append(f"Character: {character.get('name')} (age {character.get('age')})")
    lines.append(f"  Appearance : {appearance.get('description')}")
    lines.append(f"  Hair       : {appearance.get('hair')}")
    lines.append(f"  Clothing   : {appearance.get('clothing')}")
    lines.append("  Continuity : maintain the same character appearance, hairstyle, clothing and facial features throughout the clip.")
    lines.append("")

    lines.append("-" * 78)
    lines.append("VISUAL ACTION")
    lines.append("-" * 78)
    lines.append(clip.get("action", ""))
    lines.append("")

    lines.append("-" * 78)
    lines.append("DIALOGUE (spoken, on-screen lip-sync)")
    lines.append("-" * 78)
    lines.append(f"Language: {dialogue.get('language')}")
    lines.append(f'"{dialogue.get("text", "")}"')
    lines.append("")

    camera = clip.get("camera") or {}
    lines.append("-" * 78)
    lines.append("CAMERA")
    lines.append("-" * 78)
    if camera:
        lines.append(f"Shot: {camera.get('shot', 'not specified')}")
        lines.append(f"Movement: {camera.get('movement', 'not specified')}")
    else:
        lines.append("NOT SPECIFIED in JSON V1 — confirm framing before generation.")
    lines.append("")

    lines.append("-" * 78)
    lines.append("ON-SCREEN TEXT")
    lines.append("-" * 78)
    lines.append(str(clip.get("on_screen_text", "")))
    lines.append("")

    audio = clip.get("audio") or {}
    lines.append("-" * 78)
    lines.append("AUDIO")
    lines.append("-" * 78)
    lines.append(f"Language        : {dialogue.get('language')}")
    lines.append(f"Lip-sync        : {str(audio.get('lip_sync', False)).lower()}")
    lines.append(f"Subtitles       : {str(audio.get('subtitles', False)).lower()}")
    lines.append(f"Additional dialogue: {str(audio.get('additional_dialogue', False)).lower()}")
    lines.append("")

    corrections = QA_CORRECTIONS.get(clip_id, [])
    if corrections:
        lines.append("-" * 78)
        lines.append("QA PROPOSED CORRECTIONS APPLIED TO THIS PROMPT")
        lines.append("-" * 78)
        for index, correction in enumerate(corrections, start=1):
            lines.append(f"{index}. {correction}")
        lines.append("")

    lines.append("-" * 78)
    lines.append("NEGATIVE / SCOPE CONSTRAINTS")
    lines.append("-" * 78)
    lines.append("- Keep the same classroom, character design and visual style as the approved reference.")
    lines.append("- Do not add characters, settings or objects that are not described above.")
    lines.append("- Keep French and English dialogue strictly separate; this clip is French only.")
    lines.append("- Do not introduce spelling errors in on-screen text.")
    lines.append("")

    lines.append("=" * 78)
    lines.append("END OF PROMPT PACKET")
    lines.append("=" * 78)
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Assemble a Google Flow prompt packet from a JSON V1 scenario (read-only, never submits)."
    )
    parser.add_argument("--json", required=True, help="path to the JSON V1 scenario file")
    parser.add_argument("--clip", required=True, help="clip id to assemble (e.g. CLIP_001)")
    args = parser.parse_args(argv)

    path = Path(args.json)
    try:
        doc = load_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        return fail(str(exc))

    errors = validate(doc)
    if errors:
        for error in errors:
            print(f"VALIDATION ERROR: {error}", file=sys.stderr)
        return 2

    clip, scene_id, refs, _location_id, problem = resolve(doc, args.clip)
    if problem:
        return fail(problem)

    warnings = unresolved_ids(doc, clip, refs)

    print(build_prompt(doc, clip, scene_id, refs, args.clip))

    if warnings:
        print()
        print("-" * 78)
        print("WARNINGS — UNRESOLVED IDENTIFIERS (must be resolved before generation)")
        print("-" * 78)
        for warning in warnings:
            print(f"- {warning}")

    print()
    print("=" * 78)
    print("SUBMISSION GATE: CLOSED")
    print("=" * 78)
    print("No Google Flow / video-generation integration exists in this environment.")
    print("This script made no network call, submitted nothing, generated nothing,")
    print("and spent no credits. To actually generate, a Flow integration with")
    print("resolved entity/voice IDs and explicit human approval must be added first.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())