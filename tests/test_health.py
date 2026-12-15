import re

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_service_and_semver_version() -> None:
    """CA-01.1 El servicio responde su estado y una versión semver."""
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "estado": "ok",
        "servicio": "pedidos-api",
        "version": "0.1.0",
    }
    assert re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", response.json()["version"])


def test_documentation_is_published() -> None:
    """CA-01.2 La documentación está publicada."""
    response = client.get("/docs")

    assert response.status_code == 200
