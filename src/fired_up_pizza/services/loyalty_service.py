"""Loyalty service — aggregate root for loyalty account management."""

from fired_up_pizza.db.models.loyalty import LoyaltyAccount, LoyaltyTransaction
from fired_up_pizza.db.repositories.loyalty import (
    LoyaltyAccountRepository,
    LoyaltyTransactionRepository,
)
from fired_up_pizza.errors import ConflictError, NotFoundError


class LoyaltyService:
    """Encapsulates loyalty business logic.

    Parameters
    ----------
    loyalty_account_repo : LoyaltyAccountRepository
    loyalty_transaction_repo : LoyaltyTransactionRepository
    """

    def __init__(
        self,
        loyalty_account_repo: LoyaltyAccountRepository,
        loyalty_transaction_repo: LoyaltyTransactionRepository,
    ) -> None:
        self._account_repo = loyalty_account_repo
        self._txn_repo = loyalty_transaction_repo

    async def create_account(self, customer_id: int) -> LoyaltyAccount:
        """Create a new loyalty account for a customer.

        Parameters
        ----------
        customer_id : int

        Returns
        -------
        LoyaltyAccount

        Raises
        ------
        ConflictError
            If the customer already has a loyalty account.
        """
        existing = await self._account_repo.get_by_customer_id(customer_id)
        if existing is not None:
            raise ConflictError(f"Customer {customer_id} already has a loyalty account")
        account = LoyaltyAccount(
            customer_id=customer_id, points_balance=0, transactions=[]
        )
        return await self._account_repo.add(account)

    async def get_account(self, account_id: int) -> LoyaltyAccount:
        """Retrieve a loyalty account by ID.

        Parameters
        ----------
        account_id : int

        Returns
        -------
        LoyaltyAccount

        Raises
        ------
        NotFoundError
        """
        account = await self._account_repo.get(account_id)
        if account is None:
            raise NotFoundError(f"Loyalty account {account_id} not found")
        return account

    async def get_account_by_customer(self, customer_id: int) -> LoyaltyAccount:
        """Retrieve a loyalty account by customer ID.

        Parameters
        ----------
        customer_id : int

        Returns
        -------
        LoyaltyAccount

        Raises
        ------
        NotFoundError
        """
        account = await self._account_repo.get_by_customer_id(customer_id)
        if account is None:
            raise NotFoundError(f"Loyalty account for customer {customer_id} not found")
        return account

    async def record_transaction(
        self,
        account_id: int,
        order_id: int | None,
        points_delta: int,
        reason: str,
    ) -> LoyaltyTransaction:
        """Record a loyalty points transaction and update the balance.

        Parameters
        ----------
        account_id : int
        order_id : int | None
        points_delta : int
        reason : str

        Returns
        -------
        LoyaltyTransaction

        Raises
        ------
        NotFoundError
        """
        account = await self._account_repo.get(account_id)
        if account is None:
            raise NotFoundError(f"Loyalty account {account_id} not found")

        account.points_balance += points_delta
        await self._account_repo.update(account)

        txn = LoyaltyTransaction(
            loyalty_account_id=account_id,
            order_id=order_id,
            points_delta=points_delta,
            reason=reason,
        )
        return await self._txn_repo.add(txn)
