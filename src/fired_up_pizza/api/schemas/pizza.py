"""Pizza Pydantic schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PizzaCreate(BaseModel):
    """Request model for creating a pizza."""

    model_config = ConfigDict(extra="forbid")

    name: str
    description: str | None = None
    base_price_cents: int = Field(..., ge=0)


class PizzaUpdate(BaseModel):
    """Request model for updating a pizza."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = None
    description: str | None = None
    base_price_cents: int | None = Field(None, ge=0)


class PizzaRead(BaseModel):
    """Response model for a pizza."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    base_price_cents: int
    created_at: datetime
    updated_at: datetime
