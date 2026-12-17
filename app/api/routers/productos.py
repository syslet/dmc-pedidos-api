from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from app.api.dependencias import obtener_productos_service
from app.domain.errores import ProductoNoEncontradoError
from app.domain.modelos import Producto
from app.services.productos import ProductosService

router = APIRouter()


@router.get("/productos", response_model=list[Producto])
def listar_productos(
    servicio: Annotated[ProductosService, Depends(obtener_productos_service)],
    categoria: Annotated[str | None, Query()] = None,
    incluir_inactivos: Annotated[bool, Query()] = False,
) -> list[Producto]:
    return servicio.listar_productos(
        categoria=categoria,
        incluir_inactivos=incluir_inactivos,
    )


@router.get("/productos/{sku}", response_model=Producto)
def obtener_producto(
    sku: Annotated[str, Path(pattern=r"^[A-Z]{3}-[0-9]{3}$")],
    servicio: Annotated[ProductosService, Depends(obtener_productos_service)],
) -> Producto:
    try:
        return servicio.obtener_producto(sku)
    except ProductoNoEncontradoError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
