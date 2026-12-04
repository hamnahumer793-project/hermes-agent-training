
import json
from pathlib import Path

JSON_FILE = Path(__file__).parent / "Additional_Scenarios_V1.json"


def validate_json():
    errors = []
    warnings = []

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("FAIL: JSON file not found.")
        print(f"Expected file: {JSON_FILE}")
        return
    except json.JSONDecodeError as error:
        print("FAIL: Invalid JSON syntax.")
        print(f"Details: {error}")
        return

    print("JSON syntax: PASS")

    # Check required top-level sections
    required_sections = [
        "schema_version",
        "project",
        "generation_settings",
        "characters",
        "locations",
        "scenes",
        "quality_control",
        "post_production"
    ]

    for section in required_sections:
        if section not in data:
            errors.append(f"Missing section: {section}")

    if errors:
        print("\nValidation errors:")
        for error in errors:
            print("-", error)
        return

    project = data["project"]
    characters = data["characters"]
    locations = data["locations"]
    scenes = data["scenes"]

    # Check project information
    for field in ["id", "grade", "subject", "lesson_id", "title", "language"]:
        if not project.get(field):
            errors.append(f"Missing project field: {field}")

    # Collect character and location IDs
    character_ids = [item.get("id") for item in characters]
    location_ids = [item.get("id") for item in locations]

    if len(character_ids) != len(set(character_ids)):
        errors.append("Duplicate character IDs found.")

    if len(location_ids) != len(set(location_ids)):
        errors.append("Duplicate location IDs found.")

    clip_count = 0
    clip_ids = []

    # Check scenes and clips
    for scene in scenes:
        location_id = scene.get("location_id")

        if location_id not in location_ids:
            errors.append(
                f"Scene {scene.get('id')} uses an unknown location ID."
            )

        for clip in scene.get("clips", []):
            clip_count += 1
            clip_ids.append(clip.get("id"))

            if clip.get("duration_seconds") != 8:
                errors.append(
                    f"Clip {clip.get('id')} is not 8 seconds long."
                )

            for character_id in clip.get("character_ids", []):
                if character_id not in character_ids:
                    errors.append(
                        f"Clip {clip.get('id')} uses an unknown character ID."
                    )

            dialogue = clip.get("dialogue", {})
            if dialogue:
                if dialogue.get("character_id") not in character_ids:
                    errors.append(
                        f"Clip {clip.get('id')} has an unknown dialogue character."
                    )

                if dialogue.get("language") != project.get("language"):
                    errors.append(
                        f"Clip {clip.get('id')} dialogue language "
                        "does not match the project language."
                    )

                if not dialogue.get("text"):
                    errors.append(
                        f"Clip {clip.get('id')} has empty dialogue."
                    )

    if len(clip_ids) != len(set(clip_ids)):
        errors.append("Duplicate clip IDs found.")

    # Report unresolved Flow IDs
    for character in characters:
        voices = character.get("voices", {})

        for language, voice in voices.items():
            if voice.get("flow_voice_id") is None:
                warnings.append(
                    f"Flow voice ID is unresolved for "
                    f"{character.get('name')} ({language})."
                )

        if character.get("flow_entity_id") is None:
            warnings.append(
                f"Flow character entity ID is unresolved for "
                f"{character.get('name')}."
            )

    print(f"Scenes checked: {len(scenes)}")
    print(f"Clips checked: {clip_count}")

    if errors:
        print("\nVALIDATION RESULT: FAIL")
        for error in errors:
            print("ERROR:", error)
    else:
        print("\nVALIDATION RESULT: PASS")

    if warnings:
        print("\nWARNINGS (require manual review):")
        for warning in warnings:
            print("-", warning)


if __name__ == "__main__":
    validate_json()
