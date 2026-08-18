"""Health check endpoint."""

from fastapi import APIRouter

from fired_up_pizza.api.schemas.health import HealthRead

router = APIRouter()


@router.get("/health", response_model=HealthRead)
async def health() -> HealthRead:
    """Return a simple status indicating the service is alive."""
    return HealthRead(status="ok")
