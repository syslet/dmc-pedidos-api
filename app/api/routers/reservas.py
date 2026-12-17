from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencias import obtener_stock_service
from app.domain.errores import (
    AlmacenNoEncontradoError,
    ProductoInactivoError,
    ProductoNoEncontradoError,
    StockInsuficienteError,
)
from app.domain.modelos import ReservaRequest, ReservaRespuesta
from app.services.stock import StockService

router = APIRouter()


@router.post(
    "/reservas",
    response_model=ReservaRespuesta,
    status_code=status.HTTP_201_CREATED,
)
def crear_reserva(
    request: ReservaRequest,
    servicio: Annotated[StockService, Depends(obtener_stock_service)],
) -> ReservaRespuesta:
    try:
        return servicio.reservar(request)
    except ProductoNoEncontradoError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except AlmacenNoEncontradoError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except ProductoInactivoError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    except StockInsuficienteError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
