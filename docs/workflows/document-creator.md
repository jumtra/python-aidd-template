# Auto Documentation Update (PR)

## Overview
This workflow, named '📚Auto-update docs with Gemini CLI (PR)', automates the generation and update of documentation using the Gemini CLI. It ensures that the project's documentation, including `README.md`, files under `docs/`, and `CHANGELOG.md`, remains synchronized with the codebase. It also manages GitHub configurations and templates.

## Trigger
This workflow runs:
- Manually via `workflow_dispatch`.
- Daily on a schedule (`02:00 UTC`).

## Jobs

### `update-docs`
This job performs the automated documentation generation and update.

- **Runs on**: `ubuntu-latest`
- **Steps**:
    - **Checkout repository**: Checks out the repository content.
    - **Run Gemini CLI to generate/update docs**: Uses `google-github-actions/run-gemini-cli` to analyze the repository and update documentation based on a detailed prompt.
        - **Inputs**:
            - `gemini_api_key`: API key for Gemini, retrieved from GitHub secrets.
            - `prompt`: Instructions for the AI to generate and update documentation, synchronize `README.md`, maintain navigation files, update `CHANGELOG.md`, manage GitHub configurations, and analyze source/test code.
    - **Prepare branch and commit only if docs changed**: Creates a new branch, commits the changes if any, and pushes the branch.
    - **Create Pull Request**: Creates a pull request to merge the documentation updates into the `main` branch.

For setup instructions, including API key and permissions, refer to the [GitHub Actions Configuration section in README.md](../../README.md#github-actions-configuration).