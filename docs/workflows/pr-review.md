# Gemini PR Review

## Overview
This workflow, named 'Gemini PR Review', provides a 24/7 automated code review system. It aims to save human resources and apply consistent review standards by leveraging AI for detailed pull request analysis. For setup instructions, including API key and permissions, refer to the [GitHub Actions Configuration section in README.md](../../README.md#github-actions-configuration).

## Trigger
This workflow runs when:
- A pull request is `opened` or `synchronize` (new commits are pushed to the PR branch).
- A comment is `created` on an issue or pull request.

## Jobs

### `review-pr`
This job performs the automated pull request review.

- **Runs on**: `ubuntu-latest`
- **Steps**:
    - **Run Gemini PR Review**:
        - Uses `google-github-actions/run-gemini-cli` to conduct a detailed pull request review.
        - **Inputs**:
            - `gemini_api_key`: API key for Gemini, retrieved from GitHub secrets.
            - `settings`: Configuration for the Gemini CLI, including `maxSessionTurns` and `coreTools` for interacting with GitHub PRs.
            - `prompt`: Instructions for the AI to review the pull request by:
                1. Checking code quality and best practices.
                2. Detecting potential bugs and security issues.
                3. Pointing out performance issues.
                4. Providing suggestions for improvement.
