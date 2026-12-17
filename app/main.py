from fastapi import FastAPI

from app.api.routers.health import router as health_router
from app.api.routers.productos import router as productos_router
from app.api.routers.reservas import router as reservas_router
from app.api.routers.stock import router as stock_router

app = FastAPI(title="pedidos-api", version="0.1.0")
app.include_router(health_router, prefix="/api/v1")
app.include_router(productos_router, prefix="/api/v1")
app.include_router(stock_router, prefix="/api/v1")
app.include_router(reservas_router, prefix="/api/v1")
