"""Order and OrderItem repositories."""

from collections.abc import Sequence

from sqlalchemy import select

from fired_up_pizza.db.models.order import Order, OrderItem
from fired_up_pizza.db.repositories.base import BaseRepository


class OrderRepository(BaseRepository[Order]):
    """Repository for ``Order`` entities."""

    model = Order

    async def list_by_customer(self, customer_id: int) -> Sequence[Order]:
        """Return all orders for a given customer."""
        result = await self._session.execute(
            select(Order).where(Order.customer_id == customer_id)
        )
        return result.scalars().all()


class OrderItemRepository(BaseRepository[OrderItem]):
    """Repository for ``OrderItem`` entities."""

    model = OrderItem
