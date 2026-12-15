import json
import subprocess
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FILE_KEYS = ("file_path", "filePath", "path", "filename")


def _edited_file(event: dict[str, Any]) -> Path | None:
    tool_name = event.get("tool_name", event.get("toolName"))
    if tool_name and tool_name not in {"Edit", "Write"}:
        return None

    tool_input = event.get("tool_input", event.get("toolArgs", {}))
    if not isinstance(tool_input, dict):
        raise TypeError("El evento no contiene los argumentos de edición esperados.")

    raw_path = next(
        (tool_input[key] for key in FILE_KEYS if isinstance(tool_input.get(key), str)),
        None,
    )
    if raw_path is None:
        raise ValueError("No se encontró la ruta del archivo editado en el evento.")

    file_path = Path(raw_path)
    if not file_path.is_absolute():
        file_path = PROJECT_ROOT / file_path
    file_path = file_path.resolve()

    if not file_path.is_relative_to(PROJECT_ROOT):
        raise ValueError("El archivo editado está fuera del repositorio.")

    return file_path


def _run_ruff(arguments: list[str], file_path: Path) -> bool:
    command = [sys.executable, "-m", "ruff", *arguments, str(file_path)]
    result = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        capture_output=True,
        check=False,
        text=True,
    )

    if result.returncode == 0:
        return True

    output = result.stdout + result.stderr
    if output:
        print(output, end="" if output.endswith("\n") else "\n", file=sys.stderr)
    else:
        print(f"El comando {command!r} terminó con código {result.returncode}.", file=sys.stderr)
    return False


def main() -> int:
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict):
            raise TypeError("El evento debe ser un objeto JSON.")

        file_path = _edited_file(event)
        if file_path is None or file_path.suffix.lower() != ".py":
            print("{}")
            return 0

        if not _run_ruff(["format"], file_path):
            return 2
        if not _run_ruff(["check", "--fix"], file_path):
            return 2
    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 2

    print("{}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
