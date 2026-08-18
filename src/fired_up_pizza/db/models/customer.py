"""Customer ORM model."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from fired_up_pizza.db.base import Base
from fired_up_pizza.db.mixins import TimestampMixin

if TYPE_CHECKING:
    from fired_up_pizza.db.models.loyalty import LoyaltyAccount
    from fired_up_pizza.db.models.order import Order


class Customer(Base, TimestampMixin):
    """A customer who can place orders and earn loyalty points."""

    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    orders: Mapped[list[Order]] = relationship(
        "Order", back_populates="customer", cascade="all, delete-orphan"
    )
    loyalty_account: Mapped[LoyaltyAccount | None] = relationship(
        "LoyaltyAccount",
        back_populates="customer",
        uselist=False,
        cascade="all, delete-orphan",
    )
