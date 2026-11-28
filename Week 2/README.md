# Week 2 – Hermes Agent Integration

## Project Overview

This project demonstrates the integration of Hermes Agent with Telegram and Google Drive for an educational French Letter A lesson.

The main objective was to explore how Hermes uses AI models, tools, and skills to process instructions, work with structured educational data, and support a human approval workflow through Telegram.

## Project Objectives

- Understand how Hermes Agent invokes tools and skills.
- Explore Google Drive API access and OAuth permissions.
- Convert educational lesson content into structured JSON.
- Establish two-way communication between Telegram and Hermes.
- Implement a human approval and rejection workflow.
- Investigate how Hermes connects to its configured AI model.

## French Letter A Lesson

The educational source was used to extract and organize nine scenes for a French Letter A lesson.

| Lesson Detail | Result |
|---|---|
| Class | CP1 |
| Subject | French |
| Lesson | Letter A |
| Language | French |
| Total scenes | 9 |
| Total duration | 82 seconds |
| Processing status | Simulated |

Each scene includes a unique ID, title, prompt, voiceover, and duration.

The final structured output is available in `nine_scenes.json`.

## Work Completed

### 1. Educational Content Processing
- Extracted the French Letter A lesson content.
- Organized the lesson into nine scenes.
- Converted the scene information into structured JSON.
- Preserved the original scene order.

### 2. JSON Validation and Testing
- Created JSON schemas.
- Validated the structured lesson data.
- Ran automated tests.
- Recorded the results in the validation report.

### 3. Telegram Integration
- Connected Telegram with Hermes.
- Tested Telegram-to-Hermes communication.
- Verified that Hermes could receive instructions and return results.
- Confirmed the scene count and total lesson duration through Telegram.

### 4. Human Approval Workflow
- Implemented an approval and rejection workflow.
- Tested APPROVE and REJECT responses.
- Added an authorization check to prevent unauthorized approval actions.

### 5. Google Drive and OAuth
- Explored Google Drive API integration.
- Configured a read-only access approach using the `drive.readonly` scope.
- Tested read-only API access.
- Documented the permissions and security restrictions.

### 6. AI Model Connection
- Investigated Hermes Desktop's AI model connection.
- Documented the model provider and authentication verification requirements.
- Reviewed the difference between subscription-based access and separate API billing.

## Repository Contents

| File or Folder | Purpose |
|---|---|
| `read_french_doc.py` | Reads the French lesson source |
| `extract_all_scenes.py` | Extracts lesson scenes |
| `convert_scene.py` | Converts scene information |
| `validate_all_scenes.py` | Validates scene data |
| `test_convert_scene.py` | Tests scene conversion |
| `test_all_scenes.py` | Tests all scenes |
| `scene1.json` | Structured first scene |
| `all_nine_scenes.json` | Extracted nine-scene data |
| `nine_scenes.json` | Final structured lesson output |
| `scene_schema.json` | Schema for an individual scene |
| `all_scenes_schema.json` | Schema for all scenes |
| `validation_report.md` | Validation and testing results |
| `technical_difficulties.md` | Technical issues and solutions |
| `SETUP.md` | Setup and configuration instructions |
| `model_connection.md` | AI model connection documentation |
| `requirements.txt` | Python dependencies |
| `week2_summary.md` | Week 2 progress summary |
| `screenshots/` | Project testing evidence |
| `SKILL.md` | Approval workflow skill documentation |

## Tools and Technologies

- Hermes Desktop
- Python
- Telegram Bot API
- Google Drive API
- Google OAuth 2.0
- JSON and JSON Schema
- Pytest

## Testing Results

The following project checks were completed:

- Nine-scene JSON structure validation: Passed.
- Automated tests: Passed.
- Telegram two-way communication: Verified.
- Telegram approval and rejection workflow: Tested.
- Unauthorized-user check: Tested.
- Google Drive read-only API test: Previously successful; final OAuth availability requires re-verification.

Detailed evidence is available in the `screenshots/` folder and `validation_report.md`.

## Security and Limitations

- Google Drive access is restricted to the read-only scope.
- Credentials, API keys, and private tokens must not be uploaded to GitHub.
- The approval workflow was tested using simulated lesson data.
- No actual video, image, or audio generation was performed.
- Google Flow credits were not used.
- The currently selected AI model and authentication method should be confirmed in Hermes Desktop.

## Future Work

- Complete the final review of the Week 2 GitHub repository.
- Verify that all project documentation and evidence are included.
- Submit the completed project and demonstration recordings.
- Consider upgrading the Python environment to Python 3.11 or newer for future compatibility.
## Conclusion

Week 2 focused on integrating Hermes Agent with Telegram and Google Drive, connecting an AI model, and processing educational content into structured JSON.

The project successfully demonstrated nine-scene French Letter A extraction, JSON validation, automated testing, Telegram communication, human approval and rejection, Google Drive read-only access, and live AI model inference.

The work also addressed security, permissions, authentication, and technical compatibility considerations.

The project demonstrates how Hermes Agent can support an educational content workflow through AI tools, structured data, and human approval.
