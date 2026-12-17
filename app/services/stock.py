from app.domain.errores import (
    AlmacenNoEncontradoError,
    ProductoInactivoError,
    ProductoNoEncontradoError,
    StockInsuficienteError,
)
from app.domain.modelos import ReservaRequest, ReservaRespuesta, StockRespuesta
from app.repositories.productos import ProductosRepository
from app.repositories.stock import StockRepository


class StockService:
    def __init__(
        self,
        stock_repository: StockRepository,
        productos_repository: ProductosRepository,
    ) -> None:
        self._stock_repository = stock_repository
        self._productos_repository = productos_repository

    def consultar(self, sku: str) -> StockRespuesta:
        producto = self._productos_repository.obtener_por_sku(sku)
        if producto is None:
            raise ProductoNoEncontradoError(sku)

        almacenes = [
            self._stock_repository.obtener(sku, codigo)
            for codigo in self._stock_repository.listar_almacenes()
        ]
        almacenes_sin_nulos = [item for item in almacenes if item is not None]

        return StockRespuesta(
            sku=sku,
            disponible_total=sum(item.disponible for item in almacenes_sin_nulos),
            almacenes=almacenes_sin_nulos,
        )

    def reservar(self, request: ReservaRequest) -> ReservaRespuesta:
        producto = self._productos_repository.obtener_por_sku(request.sku)
        if producto is None:
            raise ProductoNoEncontradoError(request.sku)
        if not producto.activo:
            raise ProductoInactivoError(request.sku)
        if request.almacen not in self._stock_repository.listar_almacenes():
            raise AlmacenNoEncontradoError(request.almacen)

        actual = self._stock_repository.obtener(request.sku, request.almacen)
        disponible = actual.disponible if actual is not None else 0
        if request.cantidad > disponible:
            raise StockInsuficienteError(
                request.sku,
                request.almacen,
                disponible,
                request.cantidad,
            )

        disponible_restante = self._stock_repository.reservar(
            request.sku,
            request.almacen,
            request.cantidad,
        )
        return ReservaRespuesta(
            sku=request.sku,
            almacen=request.almacen,
            cantidad=request.cantidad,
            disponible_restante=disponible_restante,
        )
