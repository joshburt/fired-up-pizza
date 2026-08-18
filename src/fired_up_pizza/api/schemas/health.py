"""Health check schema."""

from pydantic import BaseModel


class HealthRead(BaseModel):
    """Response model for the health endpoint."""

    status: str = "ok"
