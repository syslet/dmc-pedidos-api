from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencias import obtener_health_service
from app.domain.modelos import HealthStatus
from app.services.health import HealthService

router = APIRouter()


@router.get("/health", response_model=HealthStatus)
def health(
    service: Annotated[HealthService, Depends(obtener_health_service)],
) -> HealthStatus:
    return service.obtener_estado()
