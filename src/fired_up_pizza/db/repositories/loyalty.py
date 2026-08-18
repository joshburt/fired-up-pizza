"""LoyaltyAccount and LoyaltyTransaction repositories."""

from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from fired_up_pizza.db.models.loyalty import LoyaltyAccount, LoyaltyTransaction
from fired_up_pizza.db.repositories.base import BaseRepository


class LoyaltyAccountRepository(BaseRepository[LoyaltyAccount]):
    """Repository for ``LoyaltyAccount`` entities."""

    model = LoyaltyAccount

    async def get(self, entity_id: int) -> LoyaltyAccount | None:
        """Retrieve a loyalty account by primary key, eagerly loading transactions."""
        result = await self._session.execute(
            select(LoyaltyAccount)
            .where(LoyaltyAccount.id == entity_id)
            .options(selectinload(LoyaltyAccount.transactions))
        )
        return result.scalar_one_or_none()

    async def get_by_customer_id(self, customer_id: int) -> LoyaltyAccount | None:
        """Look up a loyalty account by customer ID."""
        result = await self._session.execute(
            select(LoyaltyAccount)
            .where(LoyaltyAccount.customer_id == customer_id)
            .options(selectinload(LoyaltyAccount.transactions))
        )
        return result.scalar_one_or_none()


class LoyaltyTransactionRepository(BaseRepository[LoyaltyTransaction]):
    """Repository for ``LoyaltyTransaction`` entities."""

    model = LoyaltyTransaction

    async def list_by_account(
        self, loyalty_account_id: int
    ) -> Sequence[LoyaltyTransaction]:
        """Return all transactions for a given loyalty account."""
        result = await self._session.execute(
            select(LoyaltyTransaction).where(
                LoyaltyTransaction.loyalty_account_id == loyalty_account_id
            )
        )
        return result.scalars().all()
