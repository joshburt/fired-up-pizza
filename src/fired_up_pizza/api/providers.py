"""FastAPI dependency providers for repository and service wiring.

Every provider is a function that returns a single dependency.  Providers
chain: session → repository → service.  No god class, no service locator.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fired_up_pizza.db.repositories.customer import CustomerRepository
from fired_up_pizza.db.repositories.loyalty import (
    LoyaltyAccountRepository,
    LoyaltyTransactionRepository,
)
from fired_up_pizza.db.repositories.order import OrderItemRepository, OrderRepository
from fired_up_pizza.db.repositories.pizza import PizzaRepository
from fired_up_pizza.db.session import get_session
from fired_up_pizza.services.customer_service import CustomerService
from fired_up_pizza.services.loyalty_service import LoyaltyService
from fired_up_pizza.services.order_service import OrderService
from fired_up_pizza.services.pizza_service import PizzaService

# -- Session -------------------------------------------------------------------


def get_async_session() -> AsyncSession:
    """Return a placeholder session; the real implementation is ``db.session.get_session``."""
    raise NotImplementedError("Use db.session.get_session instead")


SessionDep = Annotated[AsyncSession, Depends(get_session)]


# -- Repositories --------------------------------------------------------------


def get_customer_repository(
    session: SessionDep,
) -> CustomerRepository:
    """Return a ``CustomerRepository`` instance."""
    return CustomerRepository(session)


def get_pizza_repository(
    session: SessionDep,
) -> PizzaRepository:
    """Return a ``PizzaRepository`` instance."""
    return PizzaRepository(session)


def get_order_repository(
    session: SessionDep,
) -> OrderRepository:
    """Return an ``OrderRepository`` instance."""
    return OrderRepository(session)


def get_order_item_repository(
    session: SessionDep,
) -> OrderItemRepository:
    """Return an ``OrderItemRepository`` instance."""
    return OrderItemRepository(session)


def get_loyalty_account_repository(
    session: SessionDep,
) -> LoyaltyAccountRepository:
    """Return a ``LoyaltyAccountRepository`` instance."""
    return LoyaltyAccountRepository(session)


def get_loyalty_transaction_repository(
    session: SessionDep,
) -> LoyaltyTransactionRepository:
    """Return a ``LoyaltyTransactionRepository`` instance."""
    return LoyaltyTransactionRepository(session)


# -- Repository type annotations -----------------------------------------------

CustomerRepoDep = Annotated[CustomerRepository, Depends(get_customer_repository)]
PizzaRepoDep = Annotated[PizzaRepository, Depends(get_pizza_repository)]
OrderRepoDep = Annotated[OrderRepository, Depends(get_order_repository)]
OrderItemRepoDep = Annotated[OrderItemRepository, Depends(get_order_item_repository)]
LoyaltyAccountRepoDep = Annotated[
    LoyaltyAccountRepository, Depends(get_loyalty_account_repository)
]
LoyaltyTransactionRepoDep = Annotated[
    LoyaltyTransactionRepository, Depends(get_loyalty_transaction_repository)
]


# -- Services ------------------------------------------------------------------


def get_customer_service(
    repo: CustomerRepoDep,
) -> CustomerService:
    """Return a ``CustomerService`` instance."""
    return CustomerService(repo)


def get_pizza_service(
    repo: PizzaRepoDep,
) -> PizzaService:
    """Return a ``PizzaService`` instance."""
    return PizzaService(repo)


def get_order_service(
    order_repo: OrderRepoDep,
    order_item_repo: OrderItemRepoDep,
    loyalty_account_repo: LoyaltyAccountRepoDep,
) -> OrderService:
    """Return an ``OrderService`` instance."""
    return OrderService(order_repo, order_item_repo, loyalty_account_repo)


def get_loyalty_service(
    account_repo: LoyaltyAccountRepoDep,
    txn_repo: LoyaltyTransactionRepoDep,
) -> LoyaltyService:
    """Return a ``LoyaltyService`` instance."""
    return LoyaltyService(account_repo, txn_repo)


# -- Service type annotations --------------------------------------------------

CustomerServiceDep = Annotated[CustomerService, Depends(get_customer_service)]
PizzaServiceDep = Annotated[PizzaService, Depends(get_pizza_service)]
OrderServiceDep = Annotated[OrderService, Depends(get_order_service)]
LoyaltyServiceDep = Annotated[LoyaltyService, Depends(get_loyalty_service)]
