# Python Code Issue Creator

## Overview
This workflow, named 'ℹ️ Python Code Issue Creator', automates the detection of code quality issues in Python files and the creation of corresponding GitHub issues. It leverages the Gemini CLI to analyze code against predefined quality standards and automatically generates issues based on a template.

## Trigger
This workflow runs when:
- Python files (`.py`) are pushed to the `main` or `develop` branches.
- Manually via `workflow_dispatch`, allowing specification of Python files to analyze and a severity threshold.

## Jobs

### `analyze-python-code`
This job performs the Python code analysis and issue creation.

- **Runs on**: `ubuntu-latest`
- **Steps**:
    - **Checkout repository**: Checks out the repository content.
    - **Setup uv**: Sets up `uv` and synchronizes dependencies.
    - **Get changed Python files**: Identifies changed Python files on push, or uses user-specified files for manual dispatch.
    - **Run Gemini Code Analysis**: Uses `google-github-actions/run-gemini-cli` to:
        - Review issue templates (`.github/ISSUE_TEMPLATE/python-quality.md`).
        - Check project rules (`GEMINI.md`).
        - Perform code quality analysis (linting, formatting, type checking, tests).
        - Check for existing issues to avoid duplicates.
        - Determine whether to create a new issue based on severity threshold.
        - Create new issues using the specified template.
        - Handle analysis failures by creating an `analysis-failed` issue.
        - **Inputs**:
            - `gemini_api_key`: API key for Gemini, retrieved from GitHub secrets.
            - `prompt`: Detailed instructions for the AI to perform code analysis and issue creation.
    - **Post Analysis Failure Comment**: Creates a GitHub issue if the Gemini analysis fails.

For setup instructions, including API key and permissions, refer to the [GitHub Actions Configuration section in README.md](../../README.md#github-actions-configuration).