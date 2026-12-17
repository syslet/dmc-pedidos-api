import os
from functools import lru_cache

from app.repositories.productos import JsonProductosRepository
from app.repositories.stock import MemoryStockRepository, StockRepositorySQLite
from app.services.health import HealthService
from app.services.productos import ProductosService
from app.services.stock import StockService


def obtener_health_service() -> HealthService:
    return HealthService()


def obtener_productos_service() -> ProductosService:
    return ProductosService(JsonProductosRepository())


def obtener_stock_service() -> StockService:
    almacenamiento = os.environ.get("PEDIDOS_ALMACENAMIENTO", "memoria").casefold()
    if almacenamiento not in {"memoria", "sqlite"}:
        raise ValueError("PEDIDOS_ALMACENAMIENTO debe ser 'memoria' o 'sqlite'")
    return _crear_stock_service(almacenamiento)


@lru_cache
def _crear_stock_service(almacenamiento: str) -> StockService:
    repositorio = StockRepositorySQLite() if almacenamiento == "sqlite" else MemoryStockRepository()
    return StockService(
        repositorio,
        JsonProductosRepository(),
    )
