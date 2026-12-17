# AGENTS.md

## Convenciones

Sigue la spec técnica @specs/01-convenciones.md y la historia @specs/03-historias-sesion2.md.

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

1. Para cada HU, ejecuta primero `/hu-a-tests HU-xx` y deja los tests en rojo.
2. Después prepara el plan en modo plan y luego implementa; cada test lleva su ID en el docstring (`"""CA-XX.Y ..."""`).
3. No edites los tests de criterios para hacerlos pasar; corrige el código. Termina cada tarea con `/verificar`.
## Nunca

- Editar `specs/` o `data/`.
- Hacer `git push`.
- Leer `.env`.
