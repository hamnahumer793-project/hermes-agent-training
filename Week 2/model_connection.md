# Week 2 – Hermes AI Model Connection

## 1. Overview

Hermes Agent uses an AI model to understand user instructions, generate responses, and coordinate tool and skill execution.

For this project, Hermes Desktop is connected to the Nous Portal provider.

## 2. Model Connection

The following configuration was verified in the installed Hermes environment:

- **Selected model:** `upstage/solar-mini4:free`
- **Provider:** Nous Portal (`nous`)
- **Inference endpoint:** `https://inference-api.nousresearch.com/v1`
- **Authentication method:** OAuth device-code authentication
- **OAuth scope:** `inference:invoke`
- **Configuration source:** Hermes `config.yaml`

## 3. How the Connection Works

1. The user sends a message to Hermes.
2. Hermes sends the request to its configured AI model through the selected provider.
3. The model interprets the request and generates a response.
4. Hermes can coordinate permitted tools and skills when required.
5. The result is returned to the user.

## 4. Subscription and API Access

A subscription and direct API access are not necessarily the same thing.

Hermes was authenticated through the Nous Portal using its OAuth device-code flow.

A Claude Max subscription should not be assumed to include API credits for Hermes or other providers.

The authentication method and access arrangements should be verified from the installed environment rather than assumed.

## 5. Live AI Model Verification

**Status: PASSED**

The following checks were performed:

- Selected model identified successfully.
- Nous Portal
