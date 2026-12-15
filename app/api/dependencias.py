from app.services.health import HealthService


def obtener_health_service() -> HealthService:
    return HealthService()
