from pydantic import BaseModel


class HealthStatus(BaseModel):
    estado: str
    servicio: str
    version: str
