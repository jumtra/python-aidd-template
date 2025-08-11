# Gemini CLI Assistant

## Overview
This workflow, named 'Gemini CLI Assistant', enables interaction with an AI assistant directly from GitHub issue comments. It listens for comments containing `@gemini-cli` and then uses the Gemini CLI to process the user's request, such as fixing bugs, writing tests, or suggesting code improvements. For setup instructions, including API key and permissions, refer to the [GitHub Actions Configuration section in README.md](../../README.md#github-actions-configuration).

## Trigger
This workflow runs when a new comment is created on an issue or pull request, and the comment body contains the `@gemini-cli` mention.

## Usage Examples
- `@gemini-cli このバグを修正してください` (Please fix this bug)
- `@gemini-cli この機能のテストを書いてください` (Please write tests for this feature)
- `@gemini-cli コードの改善案を提案してください` (Please suggest code improvements)

## Jobs

### `ai-assistant`
This job processes the AI assistant's response.

- **Runs on**: `ubuntu-latest`
- **Conditional execution**: Only runs if the comment body contains `@gemini-cli`.
- **Steps**:
    - **Gemini CLI Response**:
        - Uses `google-github-actions/run-gemini-cli` to act as a collaboration assistant.
        - **Inputs**:
            - `gemini_api_key`: API key for Gemini, retrieved from GitHub secrets.
            - `prompt`: Instructions for the AI to:
                - Analyze user requests.
                - Implement appropriate code modifications.
                - Create test cases.
                - Update documentation.
