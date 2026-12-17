import pytest


def test_ca_04_1_reserva_exitosa(cliente) -> None:
    """CA-04.1 Reserva exitosa."""
    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 30},
    )

    assert response.status_code == 201
    assert response.json()["disponible_restante"] == 70

    stock = cliente.get("/api/v1/stock/BEB-001")
    assert stock.status_code == 200
    lim = next(
        item for item in stock.json()["almacenes"] if item["almacen"] == "LIM"
    )
    assert lim["reservado"] == 50
    assert lim["disponible"] == 70


def test_ca_04_2_stock_insuficiente_sin_cambio(cliente) -> None:
    """CA-04.2 Stock insuficiente."""
    antes = cliente.get("/api/v1/stock/BEB-001")

    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 150},
    )

    assert response.status_code == 409
    assert response.json() == {
        "detail": (
            "Stock insuficiente de BEB-001 en LIM: "
            "disponible 100, solicitado 150"
        )
    }

    despues = cliente.get("/api/v1/stock/BEB-001")
    assert despues.status_code == 200
    assert despues.json() == antes.json()


def test_ca_04_3_reserva_exactamente_disponible(cliente) -> None:
    """CA-04.3 Reserva exactamente lo disponible."""
    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "BEB-001", "almacen": "AQP", "cantidad": 30},
    )

    assert response.status_code == 201
    assert response.json()["disponible_restante"] == 0


def test_ca_04_4_producto_inactivo(cliente) -> None:
    """CA-04.4 Producto inactivo."""
    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "ABA-003", "almacen": "LIM", "cantidad": 5},
    )

    assert response.status_code == 409
    assert response.json() == {"detail": "Producto ABA-003 inactivo"}


def test_ca_04_5_almacen_inexistente(cliente) -> None:
    """CA-04.5 Almacen inexistente."""
    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "BEB-001", "almacen": "CUS", "cantidad": 5},
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Almacén CUS no encontrado"}


@pytest.mark.parametrize("cantidad", [0, -5])
def test_ca_04_6_cantidad_invalida(cliente, cantidad) -> None:
    """CA-04.6 Cantidad invalida."""
    response = cliente.post(
        "/api/v1/reservas",
        json={"sku": "BEB-001", "almacen": "LIM", "cantidad": cantidad},
    )

    assert response.status_code == 422
