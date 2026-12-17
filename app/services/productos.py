from app.domain.errores import ProductoNoEncontradoError
from app.domain.modelos import Producto
from app.repositories.productos import ProductosRepository


class ProductosService:
    def __init__(self, repositorio: ProductosRepository) -> None:
        self._repositorio = repositorio

    def listar_productos(
        self,
        categoria: str | None = None,
        incluir_inactivos: bool = False,
    ) -> list[Producto]:
        productos = self._repositorio.listar()

        if not incluir_inactivos:
            productos = [producto for producto in productos if producto.activo]

        if categoria is not None:
            categoria_normalizada = categoria.strip().casefold()
            productos = [
                producto
                for producto in productos
                if producto.categoria.strip().casefold() == categoria_normalizada
            ]

        return sorted(productos, key=lambda producto: producto.nombre.casefold())

    def obtener_producto(self, sku: str) -> Producto:
        producto = self._repositorio.obtener_por_sku(sku)
        if producto is None:
            raise ProductoNoEncontradoError(sku)
        return producto
