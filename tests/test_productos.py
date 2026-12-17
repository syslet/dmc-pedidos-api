from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_listar_catalogo_activo_ordenado_por_nombre() -> None:
    """CA-02.1 Lista los productos activos ordenados por nombre."""
    response = client.get("/api/v1/productos")

    assert response.status_code == 200
    productos = response.json()
    assert len(productos) == 7
    assert all(producto["activo"] for producto in productos)
    assert [producto["nombre"].casefold() for producto in productos] == sorted(
        producto["nombre"].casefold() for producto in productos
    )
    assert all(
        isinstance(producto["precio"], str)
        and len(producto["precio"].rsplit(".", maxsplit=1)[-1]) == 2
        for producto in productos
    )


def test_filtrar_por_categoria_sin_distinguir_mayusculas_ni_espacios() -> None:
    """CA-02.2 Filtra por categoría ignorando mayúsculas y espacios exteriores."""
    response = client.get(
        "/api/v1/productos",
        params={"categoria": "  BEBIDAS  "},
    )

    assert response.status_code == 200
    productos = response.json()
    assert len(productos) == 3
    assert all(producto["categoria"] == "bebidas" for producto in productos)


def test_incluir_productos_inactivos() -> None:
    """CA-02.3 Incluye productos activos e inactivos cuando se solicita."""
    response = client.get("/api/v1/productos", params={"incluir_inactivos": "true"})

    assert response.status_code == 200
    productos = response.json()
    assert len(productos) == 8
    assert any(not producto["activo"] for producto in productos)


def test_obtener_detalle_de_producto_con_precio_serializado() -> None:
    """CA-02.4 Devuelve el detalle del producto con precio de dos decimales."""
    response = client.get("/api/v1/productos/BEB-001")

    assert response.status_code == 200
    assert response.json() == {
        "sku": "BEB-001",
        "nombre": "Agua mineral sin gas 625 ml",
        "categoria": "bebidas",
        "unidad": "paquete x 15",
        "precio": "18.50",
        "activo": True,
    }


def test_producto_inexistente_devuelve_404() -> None:
    """CA-02.5 Devuelve 404 con el detalle exacto para un SKU inexistente."""
    response = client.get("/api/v1/productos/BEB-999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Producto BEB-999 no encontrado"}


def test_sku_con_formato_invalido_devuelve_422() -> None:
    """CA-02.6 Rechaza un SKU con formato inválido."""
    response = client.get("/api/v1/productos/beb-1")

    assert response.status_code == 422
