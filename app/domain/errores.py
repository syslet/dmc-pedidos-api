class ProductoNoEncontradoError(Exception):
    def __init__(self, sku: str) -> None:
        self.sku = sku
        super().__init__(f"Producto {sku} no encontrado")


class ProductoInactivoError(Exception):
    def __init__(self, sku: str) -> None:
        self.sku = sku
        super().__init__(f"Producto {sku} inactivo")


class AlmacenNoEncontradoError(Exception):
    def __init__(self, codigo: str) -> None:
        self.codigo = codigo
        super().__init__(f"Almacén {codigo} no encontrado")


class StockInsuficienteError(Exception):
    def __init__(self, sku: str, almacen: str, disponible: int, solicitado: int) -> None:
        self.sku = sku
        self.almacen = almacen
        self.disponible = disponible
        self.solicitado = solicitado
        super().__init__(
            f"Stock insuficiente de {sku} en {almacen}: "
            f"disponible {disponible}, solicitado {solicitado}"
        )
