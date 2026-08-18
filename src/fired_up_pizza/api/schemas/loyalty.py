"""Loyalty Pydantic schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class LoyaltyAccountCreate(BaseModel):
    """Request model for creating a loyalty account."""

    model_config = ConfigDict(extra="forbid")

    customer_id: int


class LoyaltyTransactionRead(BaseModel):
    """Response model for a loyalty transaction."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    loyalty_account_id: int
    order_id: int | None
    points_delta: int
    reason: str
    created_at: datetime


class LoyaltyAccountRead(BaseModel):
    """Response model for a loyalty account."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    points_balance: int
    transactions: list[LoyaltyTransactionRead]
    created_at: datetime
    updated_at: datetime
