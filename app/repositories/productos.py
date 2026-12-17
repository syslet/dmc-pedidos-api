import json
from pathlib import Path
from typing import Protocol

from app.domain.modelos import Producto


class ProductosRepository(Protocol):
    def listar(self) -> list[Producto]: ...

    def obtener_por_sku(self, sku: str) -> Producto | None: ...


class JsonProductosRepository:
    def __init__(self, seed_path: Path | None = None) -> None:
        self._seed_path = (
            seed_path
            if seed_path is not None
            else Path(__file__).resolve().parents[2] / "data" / "productos_seed.json"
        )

    def listar(self) -> list[Producto]:
        productos = json.loads(self._seed_path.read_text(encoding="utf-8"))
        return [Producto.model_validate(producto) for producto in productos]

    def obtener_por_sku(self, sku: str) -> Producto | None:
        return next((producto for producto in self.listar() if producto.sku == sku), None)
