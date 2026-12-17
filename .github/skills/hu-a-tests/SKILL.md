---
name: hu-a-tests
description: Convierte los criterios Gherkin de una historia en tests de pytest, uno por criterio, antes de escribir el código; se usa con /hu-a-tests seguido del ID de la historia.
---

Recibe el ID de la historia en `$ARGUMENTS` (por ejemplo, `HU-02`). Trabaja desde la raíz del repositorio y sigue este flujo:

1. Busca en `specs/` la historia cuyo ID coincida exactamente con `$ARGUMENTS` y extrae sus criterios Gherkin `CA-xx.y`. Si no encuentras la historia, pregunta cuál es la fuente correcta y detente; no deduzcas los criterios ni continúes con otra historia.
2. Para cada criterio no ambiguo, crea exactamente un test pytest llamado `test_ca_xx_y_<resumen>`, convirtiendo el ID a minúsculas y guiones bajos. El docstring del test debe comenzar con el ID original, por ejemplo `"""CA-02.1 ..."""`. Usa el fixture `cliente` y los valores explícitos del criterio, sin inventar resultados. Si un criterio contiene varios ejemplos, cúbrelos con `pytest.mark.parametrize` dentro de ese test. Si el criterio dice que algo «no cambia», haz una segunda consulta después de la primera y compara el estado indicado. Si no queda claro qué comparar, pide aclaración y marca ese criterio como ambiguo.
3. Escribe únicamente tests y, si falta, el fixture de pruebas compartido `cliente` en `tests/conftest.py`. No escribas ni modifiques código de la aplicación, especificaciones o datos. No cambies tests existentes para hacerlos pasar.
4. Ejecuta los tests que añadiste con `uv run python -m pytest -q <ruta-del-test>`. Revisa cada fallo: confirma que los criterios aún no implementados fallan por una respuesta HTTP `404` o `405`, no por sintaxis, importaciones, fixture u otro error del test. Si el test pasa, informa que pasó; no provoques un fallo artificial. Si falla por una causa distinta, corrige solo el test o su fixture y vuelve a ejecutarlo; nunca alteres la aplicación.
5. Responde en español con una tabla de columnas `criterio`, `test` y `estado`, una fila por criterio. Usa `ROJO (404/405)` para un test que falla por la ruta o método aún no implementado, `VERDE` para uno que pasa, `AMBIGUO` si requiere aclaración y `FALLA DE TEST` para cualquier otra causa no resuelta. Indica el nombre del test o `—` si no se pudo crear. Explica brevemente la ambigüedad en la fila correspondiente.
