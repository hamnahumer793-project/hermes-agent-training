# Week 2 – Setup Instructions

## 1. Project Overview

This project demonstrates Hermes Agent integration with Telegram and Google Drive for a French Letter A educational lesson.

The workflow uses structured JSON data containing nine lesson scenes, with a total duration of 82 seconds.

## 2. Tools and Technologies

- Hermes Desktop
- Python
- Telegram Bot API
- Google Drive API
- Google OAuth 2.0
- JSON

## 3. Hermes Desktop

1. Install Hermes Agent Desktop.
2. Complete the login process using the authorized Nous Portal account.
3. Open Hermes Desktop.
4. Check that the Hermes Gateway is running.
5. Confirm that the Telegram platform adapter is connected.

## 4. Telegram Integration

1. Configure the Telegram bot using its authorized bot token.
2. Configure the Telegram proxy if required by the network.
3. Start or restart the Hermes Gateway after configuration.
4. Send a test message through Telegram.
5. Confirm that Hermes receives the message and returns a response.

The Week 2 test confirmed the French Letter A scene count as 9 scenes and the total duration as 82 seconds.

## 5. Google Drive Read-Only Access

1. Enable the Google Drive API in Google Cloud.
2. Configure the OAuth consent screen.
3. Add the authorized account as a test user.
4. Use the `drive.readonly` OAuth scope.
5. Complete OAuth authentication.
6. Verify access using a read-only Drive API request.

**Security note:** The integration is intended for read-only access. It must not upload, modify, share, or delete Drive files.

## 6. JSON Files and Validation

The Week 2 project includes structured French Letter A scene data and JSON schema validation.

The final lesson contains:
- 9 scenes
- 82 seconds total duration
- Individual scene IDs, titles, prompts, voiceovers, and durations

Run the relevant Python validation scripts from the project directory to check the JSON data and automated tests.

## 7. Approval Workflow

The Telegram approval workflow supports:
- Approval requests
- APPROVE responses
- REJECT responses
- Unauthorized-user checks

The workflow was tested using Telegram.

## 8. Important Notes

- No real video, image, or audio generation was performed.
- Google Flow credits were not used.
- Keep bot tokens, OAuth credentials, and other secrets private.
- Do not upload credential files or tokens to GitHub.

