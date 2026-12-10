# Multi-model AI Chat Backend

## Overview
A Python command-line chat backend demonstrating a provider boundary for Mock, OpenAI, and Gemini; local credential checks; normalized responses; independent conversations; and asynchronous streaming simulation.

## Requirements
- Python 3.9+
- No third-party packages required
- No live API calls are made in this offline practical implementation.

## Run
```bash
python3 main.py
```
Choose `mock`, `openai`, or `gemini`. The mock provider works offline. OpenAI and Gemini validate that their API-key environment variables exist before any network operation; this lab intentionally does not make paid/live API calls.

To exit, type `/exit`.

## Run tests and record results
```bash
python3 run_evaluation.py
```
This executes the test suite and writes actual per-test outcomes to `evaluation.csv`.

## Architecture and API-key boundary
```text
Client (CLI)
    |
    | user prompt / normalized text
    v
Application server (provider selector, validation, conversation manager)
    |                         |
    |                         +-- holds/reads server-side environment configuration
    |                             OPENAI_API_KEY / GEMINI_API_KEY
    |
    +---- OpenAI provider boundary ----> OpenAI API (not called in this offline lab)
    |
    +---- Gemini provider boundary ----> Gemini API (not called in this offline lab)
    |
    +---- Mock provider (local fixtures)
```
API keys belong on the application-server side, never in the CLI/client or source control.

## Key observations
1. Provider names are explicitly validated; unknown names raise a clear local error.
2. Missing API credentials are detected locally before any network call.
3. Separate conversation instances keep their message histories isolated; streaming tests combine chunks and handle interruption.

## Test coverage
Valid/empty/error response fixtures, unknown provider, missing OpenAI/Gemini credentials, independent conversations, three-chunk stream, interrupted stream, and response normalization.
