# Week 2 – Setup Instructions

## 1. Project Overview

This project demonstrates Hermes Agent integration with Telegram and Google Drive for a French Letter A educational lesson.

The workflow uses structured JSON data containing nine lesson scenes, with a total duration of 82 seconds.
## JSON Validation and Testing

After setting up the project, open the Week 2 project folder in VS Code and run the following commands in the terminal.

**. Validate the JSON scenes:**

```bash
python validate_all_scenes.py
```

This checks whether the lesson JSON file follows the required structure and contains exactly nine scenes.

**. Run the automated tests:**

```bash
python -m unittest test_all_scenes.py
```

This runs the automated tests to check that valid lesson data is accepted and missing required information is rejected.

Both commands help verify that the JSON extraction and validation workflow is working correctly.

## 2. Tools and Technologies

- Hermes Desktop
- Python
- Telegram Bot API
- Google Drive API
- Google OAuth 2.0
- JSON
  
## 3. Python Environment

1. Install Python 3.10 or newer.
2. Open the Week 2 project folder in VS Code.
3. Create a virtual environment:
   `python -m venv .venv`
4. Activate the virtual environment on Windows:
   `.venv\Scripts\activate`
5. Install the required dependencies:
   `pip install -r requirements.txt`

Use the project's existing virtual environment when running the workflow.

## 4. Hermes Desktop

1. Install Hermes Agent Desktop.
2. Complete the login process using the authorized Nous Portal account.
3. Open Hermes Desktop.
4. Check that the Hermes Gateway is running.
5. Confirm that the Telegram platform adapter is connected.

## 5. Telegram Integration

1. Configure the Telegram bot using its authorized bot token.
2. Configure the Telegram proxy if required by the network.
3. Start or restart the Hermes Gateway after configuration.
4. Send a test message through Telegram.
5. Confirm that Hermes receives the message and returns a response.

The Week 2 test confirmed the French Letter A scene count as 9 scenes and the total duration as 82 seconds.

## 6. Google Drive Read-Only Access

1. Enable the Google Drive API in Google Cloud.
2. Configure the OAuth consent screen.
3. Add the authorized account as a test user.
4. Use the `drive.readonly` OAuth scope.
5. Complete OAuth authentication.
6. Verify access using a read-only Drive API request.

**Security note:** The integration is intended for read-only access. It must not upload, modify, share, or delete Drive files.

## 7. JSON Files and Validation

The Week 2 project includes structured French Letter A scene data and JSON schema validation.

The final lesson contains:
- 9 scenes
- 82 seconds total duration
- Individual scene IDs, titles, prompts, voiceovers, and durations

Run the relevant Python validation scripts from the project directory to check the JSON data and automated tests.

## 8. Approval Workflow

The Telegram approval workflow supports:
- Approval requests
- APPROVE responses
- REJECT responses
- Unauthorized-user checks

The workflow was tested using Telegram.

## 9. AI Model Connection

1. Open Hermes Desktop.
2. Check the configured AI model and provider.
3. Verify that the authentication method is available.
4. Run a simple prompt to test live inference.
5. Confirm that Hermes returns a successful response.

The Week 2 model connection and live inference test were completed successfully.

Do not share authentication tokens or private credentials.

## 10. Important Notes

- No real video, image, or audio generation was performed.
- Google Flow credits were not used.
- Keep bot tokens, OAuth credentials, and other secrets private.
- Do not upload credential files or tokens to GitHub.

