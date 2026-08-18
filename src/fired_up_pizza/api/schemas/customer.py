"""Customer Pydantic schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CustomerCreate(BaseModel):
    """Request model for creating a customer."""

    model_config = ConfigDict(extra="forbid")

    name: str
    email: str


class CustomerUpdate(BaseModel):
    """Request model for updating a customer."""

    model_config = ConfigDict(extra="forbid")

    name: str | None = None
    email: str | None = None


class CustomerRead(BaseModel):
    """Response model for a customer."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    created_at: datetime
    updated_at: datetime
