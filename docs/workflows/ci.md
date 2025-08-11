# CI Workflow

## Overview
This workflow, named 'CI', is responsible for continuous integration checks. It runs on pushes to various branches and on pull requests targeting the `main` branch. It performs code quality checks, type checks, and runs tests.

## Trigger
This workflow runs when:
- Code is pushed to `main`, `dev`, `feature/**`, or `hotfix/**` branches.
- A pull request is opened or updated targeting the `main` branch.

## Jobs

### `Check`
This job performs various checks on the codebase.

- **Runs on**: `ubuntu-latest`
- **Steps**:
    - **Checkout code**: Checks out the repository content.
    - **Setup uv**: Sets up `uv` with a specified version and Python version.
    - **Sync uv**: Synchronizes dependencies using `uv sync --frozen`.
    - **Check ruff**: Runs `ruff check` for linting and code formatting checks.
    - **Run mypy**: Runs `mypy` for static type checking using `mypy.toml` configuration.
    - **Run pytest**: Executes unit tests using `pytest`.
