from decimal import Decimal

from pydantic import BaseModel, Field, field_serializer


class HealthStatus(BaseModel):
    estado: str
    servicio: str
    version: str


class Producto(BaseModel):
    sku: str
    nombre: str
    categoria: str
    unidad: str
    precio: Decimal
    activo: bool

    @field_serializer("precio")
    def serializar_precio(self, precio: Decimal) -> str:
        return f"{precio:.2f}"


class AlmacenStock(BaseModel):
    almacen: str
    fisico: int
    reservado: int
    disponible: int


class StockRespuesta(BaseModel):
    sku: str
    disponible_total: int
    almacenes: list[AlmacenStock]


class ReservaRespuesta(BaseModel):
    sku: str
    almacen: str
    cantidad: int
    disponible_restante: int


class ReservaRequest(BaseModel):
    sku: str = Field(pattern=r"^[A-Z]{3}-[0-9]{3}$")
    almacen: str
    cantidad: int = Field(gt=0)
