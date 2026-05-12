from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.health import HealthCheckResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthCheckResponse)
async def health_check() -> HealthCheckResponse:
    settings = get_settings()
    return HealthCheckResponse(status="ok", service=settings.app_name)
