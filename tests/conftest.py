import pytest
from fastapi.testclient import TestClient

from app.api.dependencias import obtener_stock_service
from app.main import app
from app.repositories.productos import JsonProductosRepository
from app.repositories.stock import MemoryStockRepository
from app.services.stock import StockService


@pytest.fixture
def cliente() -> TestClient:
    stock_repository = MemoryStockRepository()
    stock_service = StockService(
        stock_repository,
        JsonProductosRepository(),
    )
    app.dependency_overrides[obtener_stock_service] = lambda: stock_service

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
