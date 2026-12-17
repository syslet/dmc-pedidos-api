def test_ca_03_1_stock_en_los_dos_almacenes(cliente) -> None:
    """CA-03.1 Stock en los dos almacenes."""
    response = cliente.get("/api/v1/stock/BEB-001")

    assert response.status_code == 200
    body = response.json()
    assert body["sku"] == "BEB-001"
    assert body["disponible_total"] == 130
    assert [item["almacen"] for item in body["almacenes"]] == ["AQP", "LIM"]
    assert body["almacenes"] == [
        {"almacen": "AQP", "fisico": 40, "reservado": 10, "disponible": 30},
        {"almacen": "LIM", "fisico": 120, "reservado": 20, "disponible": 100},
    ]


def test_ca_03_2_producto_sin_stock_en_un_almacen(cliente) -> None:
    """CA-03.2 Producto sin stock en un almacen."""
    response = cliente.get("/api/v1/stock/CUI-001")

    assert response.status_code == 200
    body = response.json()
    assert body["disponible_total"] == 25
    assert body["almacenes"] == [
        {"almacen": "AQP", "fisico": 0, "reservado": 0, "disponible": 0},
        {"almacen": "LIM", "fisico": 30, "reservado": 5, "disponible": 25},
    ]


def test_ca_03_3_reservado_mayor_que_fisico(cliente) -> None:
    """CA-03.3 Reservado mayor que el fisico."""
    response = cliente.get("/api/v1/stock/BEB-002")

    assert response.status_code == 200
    lim = next(
        item for item in response.json()["almacenes"] if item["almacen"] == "LIM"
    )
    assert lim["disponible"] == 0
    assert lim["disponible"] >= 0


def test_ca_03_4_producto_inexistente(cliente) -> None:
    """CA-03.4 Producto inexistente."""
    response = cliente.get("/api/v1/stock/BEB-999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Producto BEB-999 no encontrado"}


def test_ca_03_5_sku_con_formato_invalido(cliente) -> None:
    """CA-03.5 SKU con formato invalido."""
    response = cliente.get("/api/v1/stock/beb-1")

    assert response.status_code == 422
