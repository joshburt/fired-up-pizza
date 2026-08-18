"""Order Pydantic schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from fired_up_pizza.db.models.order import OrderStatus


class OrderItemCreate(BaseModel):
    """Request model for a single order item within an order create."""

    model_config = ConfigDict(extra="forbid")

    pizza_id: int
    quantity: int = Field(default=1, ge=1)
    unit_price_cents: int | None = Field(None, ge=0)


class OrderCreate(BaseModel):
    """Request model for creating an order."""

    model_config = ConfigDict(extra="forbid")

    customer_id: int
    items: list[OrderItemCreate] = Field(..., min_length=1)


class OrderItemRead(BaseModel):
    """Response model for an order item."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    pizza_id: int
    quantity: int
    unit_price_cents: int


class OrderRead(BaseModel):
    """Response model for an order."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    status: OrderStatus
    total_cents: int
    placed_at: datetime
    items: list[OrderItemRead]
    created_at: datetime
    updated_at: datetime


class OrderStatusUpdate(BaseModel):
    """Request model for updating order status."""

    model_config = ConfigDict(extra="forbid")

    status: OrderStatus
