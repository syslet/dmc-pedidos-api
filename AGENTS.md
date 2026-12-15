# AGENTS.md

## Convenciones

Sigue la spec técnica enlazada: @specs/01-convenciones.md

## Comandos

| Para qué | Comando |
|---|---|
| Instalar dependencias | `uv sync` |
| Correr los tests | `uv run python -m pytest -q` |
| Revisar estilo | `uv run python -m ruff check .` y `uv run python -m ruff format --check .` |
| Levantar la API | `uv run uvicorn app.main:app --reload` |

En Windows se usa `python -m pytest` porque Smart App Control puede bloquear `pytest.exe`.

## Arquitectura innegociable

Usa la estructura:

- `app/core/`
- `app/api/routers/`
- `app/api/dependencias.py`
- `app/services/`
- `app/repositories/`
- `app/domain/`
- `tests/`

Las dependencias van siempre **api → services → repositories → domain**, nunca al revés.

## Cómo trabajamos

1. Planifica primero y luego implementa.
2. Crea un test por cada criterio de aceptación y pon su ID en el docstring:
   `"""CA-XX.Y ..."""`.
3. Si un test falla, corrige el código; no cambies el test salvo que haya cambiado la spec.

## Nunca

- Editar `specs/` o `data/`.
- Hacer `git push`.
- Leer `.env`.
