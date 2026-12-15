from app.core.configuracion import SERVICE_NAME, SERVICE_VERSION
from app.domain.modelos import HealthStatus


class HealthService:
    def obtener_estado(self) -> HealthStatus:
        return HealthStatus(
            estado="ok",
            servicio=SERVICE_NAME,
            version=SERVICE_VERSION,
        )
