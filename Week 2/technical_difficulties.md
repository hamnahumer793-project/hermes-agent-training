# Week 2 – Technical Difficulties and Solutions

During Week 2, several technical challenges were encountered while setting up and testing the Hermes Agent integration.

## 1. Telegram Proxy Connection

**Problem:** The Telegram adapter initially failed to connect because Hermes was using an outdated proxy port.

**Solution:** The Telegram proxy setting was corrected in the Hermes environment configuration, and the Gateway was restarted.

**Result:** The Gateway started successfully, and Telegram communication was verified in both directions.

## 2. Google Drive OAuth Authentication

**Problem:** Google Drive OAuth authentication was configured with read-only access, but the connection was not consistently available during later testing.

**Solution:** The OAuth configuration and authentication status were reviewed. Further verification is still required.

**Result:** An earlier real Google Drive read-only API test succeeded. The latest OAuth status remains pending re-verification.

## 3. JSON Structure and Validation

**Problem:** The extracted French Letter A lesson content needed to be organized into a consistent JSON structure.

**Solution:** The nine scenes were converted into structured JSON with scene IDs, titles, prompts, French voiceovers, and durations.

**Result:** Schema validation and automated tests passed. The total lesson duration is 82 seconds.

## 4. Telegram Approval Workflow

**Problem:** The workflow needed to support approval and rejection while preventing unauthorized responses.

**Solution:** A simulated Telegram approval workflow was implemented using APPROVE and REJECT options with authorization checks.

**Result:** Both decisions and unauthorized-user refusal were tested successfully.

## 5. Current Limitations

- Google OAuth requires final verification.
- No video, image, or audio generation was performed.
- Google Flow was not used.
- Full end-to-end integration requires final demonstration and verification.

## Conclusion

The main
