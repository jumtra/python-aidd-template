# Project Guidelines: Python Application Development

## Core Principles

- Prioritize code readability and maintainability.
- Always use type hints; ensure `mypy` checks pass.
- Document all functions and classes with NumPy-style docstrings.
- Keep functions focused on a single responsibility to avoid complexity.
- Run auto-formatting and static analysis before committing.
- Update `README.md` if code changes necessitate it.
- Update or Create `docs/**/*.md` if code changes necessitate it.

## Coding Style

- Adhere to rules defined in `pyproject.toml`, `ruff.toml`, and `mypy.toml`.
- Ensure `uv run ruff check` passes.
- Ensure `uv run mypy . --config-file mypy.toml` passes.
- Always apply formatting with `uv run ruff format`.

- Naming Conventions:
  - Variables/Functions: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_CASE`

## File Structure

- `src/`: Main source code.
- `tests/`: Test files (pytest naming conventions).
- `docs/`: Documentation (design, API specs, etc.).
- `scripts/`: Auxiliary scripts (deployment, build, data processing, etc.).

## Dependency Management

- Introduce new external dependencies only when absolutely necessary.
- If new dependencies are required, state the reason and verify security and licenses.
- Avoid external libraries if standard library alternatives exist.
- Declare dependencies in `pyproject.toml` and synchronize with `uv sync`.

## Testing Strategy

- Use `pytest` for unit test creation.
- Always add test cases for new features.
- Ensure `uv run pytest` passes.
- Ensure test code also passes type checks.
- Always add reproduction tests for bug fixes.
