# Week 2 – Hermes AI Model Connection

## 1. Overview

Hermes Agent uses a selected AI model to understand user instructions, generate responses, and coordinate tool and skill execution.

## 2. Model Connection

Hermes Desktop was installed and authenticated through the Nous Portal.

The environment provides access to AI models through the configured provider and account. The exact active model should be confirmed in the Hermes Desktop model settings before recording its name.

## 3. How the Connection Works

1. The user sends a message to Hermes.
2. Hermes sends the request to its configured AI model.
3. The model interprets the request and determines whether tools or skills are needed.
4. Hermes executes the permitted actions.
5. The result is returned to the user.

## 4. Subscription and API Access

A subscription and API access are not necessarily the same thing.

A subscription may provide access through a supported login or provider service. Direct API access may require separate API credentials and billing.

A Claude Max subscription should not be assumed to include API credits for Hermes.

## 5. Security Considerations

- Keep API keys and authentication credentials private.
- Do not upload `.env`, token files, or client secret files to GitHub.
- Use only authorized model providers and accounts.
- Review tool permissions before allowing actions.

## 6. Verification Required

Before final submission, confirm the following in Hermes Desktop:

- The currently selected model name.
- The configured model provider.
- Whether access is through the Nous Portal subscription or a separate API key.
- Whether any additional API billing is required.

## 7. Conclusion

Hermes provides the agent environment, while the configured AI model handles language understanding and response generation. The exact model and authentication method must be verified from the installed environment rather than assumed.
