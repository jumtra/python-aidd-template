# Gemini Automated Issue Triage

## Overview
This workflow, named '🏷️ Gemini Automated Issue Triage', automates the prioritization and classification of new issues. It automatically categorizes bugs, feature requests, and improvement suggestions to streamline project management. For setup instructions, including API key and permissions, refer to the [GitHub Actions Configuration section in README.md](../../README.md#github-actions-configuration).

## Trigger
This workflow runs when:
- An issue is `opened` or `reopened`.
- A comment is `created` on an issue.

## Jobs

### `triage-issue`
This job performs the automated issue triage.

- **Runs on**: `ubuntu-latest`
- **Steps**:
    - **Checkout repository**: Checks out the repository content.
    - **Run Gemini Issue Triage**:
        - Uses `google-github-actions/run-gemini-cli` to act as an issue triage assistant.
        - **Inputs**:
            - `gemini_api_key`: API key for Gemini, retrieved from GitHub secrets.
            - `prompt`: Instructions for the AI to analyze the current GitHub issue and apply the most appropriate existing labels by:
                1. Checking available labels.
                2. Reviewing the issue's title and body.
                3. Selecting relevant labels from `kind/*`, `area/*`, and `priority/*`.
                4. Applying the selected labels to the issue.
