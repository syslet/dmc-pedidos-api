from pathlib import Path

import pytest

from app.domain.modelos import AlmacenStock
from app.repositories.stock import (
    MemoryStockRepository,
    StockRepository,
    StockRepositorySQLite,
)


@pytest.fixture(params=["memoria", "sqlite"])
def repositorio_stock(request: pytest.FixtureRequest, tmp_path: Path) -> StockRepository:
    if request.param == "memoria":
        return MemoryStockRepository()
    return StockRepositorySQLite(db_path=tmp_path / "pedidos.db")


def test_listar_almacenes_ordenados(repositorio_stock: StockRepository) -> None:
    assert repositorio_stock.listar_almacenes() == ["AQP", "LIM"]


def test_obtener_stock_inicial(repositorio_stock: StockRepository) -> None:
    assert repositorio_stock.obtener("BEB-001", "LIM") == AlmacenStock(
        almacen="LIM",
        fisico=120,
        reservado=20,
        disponible=100,
    )


def test_almacen_sin_stock_devuelve_ceros(repositorio_stock: StockRepository) -> None:
    assert repositorio_stock.obtener("CUI-001", "AQP") == AlmacenStock(
        almacen="AQP",
        fisico=0,
        reservado=0,
        disponible=0,
    )


def test_disponible_no_es_negativo(repositorio_stock: StockRepository) -> None:
    assert repositorio_stock.obtener("BEB-002", "LIM") == AlmacenStock(
        almacen="LIM",
        fisico=15,
        reservado=18,
        disponible=0,
    )


def test_reservar_actualiza_stock(repositorio_stock: StockRepository) -> None:
    assert repositorio_stock.reservar("BEB-001", "LIM", 30) == 70
    assert repositorio_stock.obtener("BEB-001", "LIM") == AlmacenStock(
        almacen="LIM",
        fisico=120,
        reservado=50,
        disponible=70,
    )


def test_reserva_sqlite_persiste_al_reabrir(tmp_path: Path) -> None:
    db_path = tmp_path / "pedidos.db"
    repositorio = StockRepositorySQLite(db_path=db_path)

    assert repositorio.reservar("BEB-001", "LIM", 30) == 70

    repositorio_reabierto = StockRepositorySQLite(db_path=db_path)
    assert repositorio_reabierto.obtener("BEB-001", "LIM") == AlmacenStock(
        almacen="LIM",
        fisico=120,
        reservado=50,
        disponible=70,
    )
