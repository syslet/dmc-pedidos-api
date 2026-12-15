# Copilot repository instructions

## Project scope

DistriAndes pedidos-api is a FastAPI REST API for wholesale orders. Session 1 implements:

- `GET /api/v1/health`
- The product catalog and product detail endpoints
- Product filtering, ordering, inactive-product handling, SKU validation, and 404 responses

This repository is currently a specification-and-data skeleton: implement the `app/` and `tests/` structures described below. Treat `specs/` and `data/` as team inputs; do not modify them unless the user explicitly changes the specification.

## Toolchain and commands

- Python 3.12 or newer, managed by `uv`; do not add `requirements.txt` or introduce `pip` workflows.
- Stack: FastAPI, Pydantic v2, Uvicorn, pytest/httpx `TestClient`, and Ruff.
- Install dependencies: `uv sync`
- Run the full test suite: `uv run python -m pytest -q`
- Run one test file: `uv run python -m pytest -q tests/test_productos.py`
- Run one test by node ID: `uv run python -m pytest -q tests/test_productos.py::test_nombre`
- On Windows, use `python -m pytest` through `uv` as shown above if `pytest.exe` may be blocked by Smart App Control.
- Check lint: `uv run python -m ruff check .`
- Check formatting: `uv run python -m ruff format --check .`
- Start the API: `uv run uvicorn app.main:app --reload`

There is no separate build command in the current repository.

## Required architecture

Use the following package layout:

- `app/core/`: configuration
- `app/api/routers/`: HTTP-only receive and validate requests, call services, and translate domain errors
- `app/api/dependencias.py`: the only composition root that constructs services and repositories
- `app/services/`: business rules (`RN-xx`), with no FastAPI imports
- `app/repositories/`: data access behind a `Protocol`
- `app/domain/`: domain models and domain errors
- `tests/`: pytest coverage

Preserve the dependency direction:

`api -> services -> repositories -> domain`

Never reverse this direction. Routers must not access repositories directly, and repositories must not depend on FastAPI or service implementations.

Product seed data is in `data/productos_seed.json`. The repository implementation should load or expose this data through the repository layer rather than hardcoding the catalog in routers or tests.

## API and domain conventions

- Use the `/api/v1` prefix.
- Use plural Spanish resource names, for example `/api/v1/productos`.
- Use Pydantic v2 models for request/response contracts and FastAPI dependencies for composition.
- Serialize monetary amounts as strings with exactly two decimal places, for example `"18.50"`.
- Perform monetary calculations with `Decimal`, not binary floats.
- A missing resource uses `404` with `{"detail": "Producto <id> no encontrado"}`.
- Invalid request or SKU format uses `422`.
- Product SKU format is exactly `AAA-000`: three uppercase letters, `-`, and three digits.
- Category filtering is case-insensitive and trims leading/trailing whitespace.
- Product listing defaults to active products only.
- `incluir_inactivos=true` includes inactive products.
- Sort the catalog by name case-insensitively.
- The health contract is:
  `{"estado": "ok", "servicio": "pedidos-api", "version": "0.1.0"}`

## Testing and acceptance criteria

- Trace each acceptance criterion in the test docstring, for example `"""CA-02.1 ..."""`.
- Cover the behavior described in `specs/02-historias-sesion1.md`, especially:
  - Health response and semver version
  - `/docs`
  - Active listing
  - Category filtering
  - Including inactive products
  - Product detail
  - Missing product
  - Invalid SKU
- Keep tests focused on HTTP behavior and service/domain behavior at their appropriate layer.
- A test failure means changing implementation code, not weakening or rewriting the test, unless the specification itself is changed.

## Source-of-truth files

- `specs/00-vision.md`: business goals, session roadmap, and domain entities
- `specs/01-convenciones.md`: stack, architecture, API conventions, and Definition of Done
- `specs/02-historias-sesion1.md`: current acceptance criteria and Gherkin scenarios
- `data/productos_seed.json`: product catalog seed data

When implementation details conflict, the current session story and conventions take precedence over assumptions; raise ambiguity instead of inventing behavior.
