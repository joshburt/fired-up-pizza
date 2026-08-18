"""Pizza ORM model."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from fired_up_pizza.db.base import Base
from fired_up_pizza.db.mixins import TimestampMixin

if TYPE_CHECKING:
    from fired_up_pizza.db.models.order import OrderItem


class Pizza(Base, TimestampMixin):
    """A menu item representing a pizza type available for ordering."""

    __tablename__ = "pizzas"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    base_price_cents: Mapped[int] = mapped_column(Integer, nullable=False)

    order_items: Mapped[list[OrderItem]] = relationship(
        "OrderItem", back_populates="pizza"
    )
