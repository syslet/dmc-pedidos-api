# Convenciones técnicas de pedidos-api

## Stack

- Python 3.12 o superior, gestionado con **uv** (nada de pip ni requirements.txt).
- FastAPI + Pydantic v2. Servidor: uvicorn.
- Pruebas: pytest + httpx (TestClient). Estilo: ruff (`line-length = 100`).

## Comandos (Windows PowerShell, macOS y Linux)

| Para qué | Comando |
|---|---|
| Instalar dependencias | `uv sync` |
| Correr los tests | `uv run python -m pytest -q` |
| Revisar estilo | `uv run python -m ruff check .` y `uv run python -m ruff format --check .` |
| Levantar la API | `uv run uvicorn app.main:app --reload` |

En Windows se usa `python -m pytest` porque Smart App Control puede bloquear `pytest.exe`.

## Arquitectura en capas

```
app/
  core/          configuración
  api/routers/   solo HTTP: recibe, valida formato, llama al servicio, traduce errores
  api/dependencias.py   único lugar donde se crean servicios y repositorios
  services/      reglas de negocio (RN-xx), sin nada de FastAPI
  repositories/  acceso a datos detrás de un Protocol
  domain/        modelos y errores del dominio
tests/
```

Las dependencias van siempre **api → services → repositories → domain**, nunca al revés.

## Convenciones de la API

- Prefijo `/api/v1`. Recursos en plural y en español (`/productos`).
- Montos en soles como **string con 2 decimales** (`"18.50"`), calculados con `Decimal`.
- Errores: 404 con `{"detail": "<Recurso> <id> no encontrado"}`; 422 para formato inválido.

## Definición de terminado (DoD)

1. Cada criterio de aceptación tiene un test con su ID en el docstring (`"""CA-02.1 ..."""`).
2. `pytest` en verde y `ruff` limpio.
3. Commit pequeño con mensaje en español (`feat: ...`, `fix: ...`).

## Reglas para agentes

- `specs/` y `data/` son entradas del equipo: el agente no las modifica.
- No se hace `git push` desde el agente.
- Si un test falla, se corrige el código, no el test (salvo que la spec haya cambiado).
