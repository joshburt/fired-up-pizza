"""LoyaltyAccount and LoyaltyTransaction ORM models."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from fired_up_pizza.db.base import Base
from fired_up_pizza.db.mixins import TimestampMixin

if TYPE_CHECKING:
    from fired_up_pizza.db.models.customer import Customer


class LoyaltyAccount(Base, TimestampMixin):
    """A customer's loyalty account tracking earned points."""

    __tablename__ = "loyalty_accounts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customers.id"), unique=True, nullable=False
    )
    points_balance: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    customer: Mapped[Customer] = relationship(
        "Customer", back_populates="loyalty_account"
    )
    transactions: Mapped[list[LoyaltyTransaction]] = relationship(
        "LoyaltyTransaction",
        back_populates="loyalty_account",
        cascade="all, delete-orphan",
    )


class LoyaltyTransaction(Base, TimestampMixin):
    """An individual points movement on a loyalty account."""

    __tablename__ = "loyalty_transactions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    loyalty_account_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("loyalty_accounts.id"), nullable=False
    )
    order_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("orders.id"), nullable=True
    )
    points_delta: Mapped[int] = mapped_column(Integer, nullable=False)
    reason: Mapped[str] = mapped_column(String(500), nullable=False)

    loyalty_account: Mapped[LoyaltyAccount] = relationship(
        "LoyaltyAccount", back_populates="transactions"
    )
