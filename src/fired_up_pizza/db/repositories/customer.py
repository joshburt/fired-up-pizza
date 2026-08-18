"""Customer repository."""

from sqlalchemy import select

from fired_up_pizza.db.models.customer import Customer
from fired_up_pizza.db.repositories.base import BaseRepository


class CustomerRepository(BaseRepository[Customer]):
    """Repository for ``Customer`` entities."""

    model = Customer

    async def get_by_email(self, email: str) -> Customer | None:
        """Look up a customer by email address."""
        result = await self._session.execute(
            select(Customer).where(Customer.email == email)
        )
        return result.scalar_one_or_none()
