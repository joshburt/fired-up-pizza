"""Pizza repository."""

from sqlalchemy import select

from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.base import BaseRepository


class PizzaRepository(BaseRepository[Pizza]):
    """Repository for ``Pizza`` entities."""

    model = Pizza

    async def get_by_name(self, name: str) -> Pizza | None:
        """Look up a pizza by name."""
        result = await self._session.execute(select(Pizza).where(Pizza.name == name))
        return result.scalar_one_or_none()
