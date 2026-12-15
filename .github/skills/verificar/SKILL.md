---
name: verificar
description: Run the repository tests and Ruff checks, then report each result in a three-row table.
---

From the repository root, run all three commands and record the exit status and concise output for
each. Run later steps even if an earlier step fails:

1. `uv run python -m pytest -q`
2. `uv run python -m ruff check .`
3. `uv run python -m ruff format --check .`

Respond with a table containing exactly these columns and three rows:

| Paso | Estado | Detalle |
|---|---|---|
| `uv run python -m pytest -q` | OK or FALLA | Brief result or error |
| `uv run python -m ruff check .` | OK or FALLA | Brief result or error |
| `uv run python -m ruff format --check .` | OK or FALLA | Brief result or error |

Use `OK` only when the command exits successfully; otherwise use `FALLA` and report the relevant
failure briefly.
