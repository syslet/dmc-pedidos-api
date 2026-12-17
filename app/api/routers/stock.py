from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path

from app.api.dependencias import obtener_stock_service
from app.domain.errores import ProductoNoEncontradoError
from app.domain.modelos import StockRespuesta
from app.services.stock import StockService

router = APIRouter()


@router.get("/stock/{sku}", response_model=StockRespuesta)
def consultar_stock(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
    servicio: Annotated[StockService, Depends(obtener_stock_service)],
) -> StockRespuesta:
    try:
        return servicio.consultar(sku)
    except ProductoNoEncontradoError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
