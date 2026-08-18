"""Order and OrderItem ORM models."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from fired_up_pizza.db.base import Base
from fired_up_pizza.db.mixins import TimestampMixin

if TYPE_CHECKING:
    from fired_up_pizza.db.models.customer import Customer
    from fired_up_pizza.db.models.pizza import Pizza


class OrderStatus(StrEnum):
    """Valid states for an order lifecycle."""

    PLACED = "placed"
    PREPARING = "preparing"
    READY = "ready"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order(Base, TimestampMixin):
    """A customer order containing one or more order items."""

    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customers.id"), nullable=False
    )
    # Stored as VARCHAR, not a native enum: PostgreSQL would require a
    # CREATE TYPE that SQLite has no equivalent for, breaking the single
    # dialect-agnostic migration chain. OrderStatus remains the only source
    # of valid values.
    status: Mapped[str] = mapped_column(
        String(50), default=OrderStatus.PLACED, nullable=False
    )
    total_cents: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    placed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    customer: Mapped[Customer] = relationship("Customer", back_populates="orders")
    items: Mapped[list[OrderItem]] = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan"
    )


class OrderItem(Base, TimestampMixin):
    """A single line item within an order."""

    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("orders.id"), nullable=False
    )
    pizza_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("pizzas.id"), nullable=False
    )
    quantity: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    unit_price_cents: Mapped[int] = mapped_column(Integer, nullable=False)

    order: Mapped[Order] = relationship("Order", back_populates="items")
    pizza: Mapped[Pizza] = relationship("Pizza", back_populates="order_items")
