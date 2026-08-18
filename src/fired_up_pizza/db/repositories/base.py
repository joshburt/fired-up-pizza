"""Generic ``BaseRepository[TModel]`` with standard CRUD operations.

Every entity repository extends this class and declares its ``model``.
Repositories ``flush()`` and ``refresh()`` but **never** ``commit()`` —
transaction boundaries belong to the session dependency.
"""

from collections.abc import Sequence
from typing import Generic, TypeVar

from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from fired_up_pizza.db.base import Base

TModel = TypeVar("TModel", bound=Base)


class BaseRepository(Generic[TModel]):
    """Generic repository providing standard CRUD operations.

    Parameters
    ----------
    session : AsyncSession
        The SQLAlchemy async session to use for all queries.
    """

    model: type[TModel]

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, entity_id: int) -> TModel | None:
        """Retrieve a single entity by primary key."""
        return await self._session.get(self.model, entity_id)

    async def list(
        self, *, limit: int | None = None, offset: int = 0
    ) -> Sequence[TModel]:
        """Retrieve a paginated list of entities."""
        stmt = select(self.model).offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def add(self, entity: TModel) -> TModel:
        """Persist a new entity and return it with generated fields populated."""
        self._session.add(entity)
        await self._session.flush()
        # Refresh only column attributes — not relationships — so that
        # lazy-loaded relationships remain available for serialization
        # (e.g. ``Order.items``, ``LoyaltyAccount.transactions``).
        mapper = inspect(entity).mapper
        col_names = [c.key for c in mapper.columns]
        await self._session.refresh(entity, col_names)
        return entity

    async def update(self, entity: TModel) -> TModel:
        """Persist changes to an existing entity."""
        await self._session.flush()
        mapper = inspect(entity).mapper
        col_names = [c.key for c in mapper.columns]
        await self._session.refresh(entity, col_names)
        return entity

    async def delete(self, entity_id: int) -> bool:
        """Delete an entity by primary key."""
        entity = await self._session.get(self.model, entity_id)
        if entity is None:
            return False
        await self._session.delete(entity)
        await self._session.flush()
        return True

    async def count(self) -> int:
        """Return the total number of entities of this type."""
        stmt = select(func.count()).select_from(self.model)
        result = await self._session.execute(stmt)
        return result.scalar_one()
