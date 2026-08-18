"""Shared test fixtures.

* ``session`` — in-memory SQLite, schema created/dropped per test.
* ``client`` — ``httpx.AsyncClient`` over ``ASGITransport`` with real services
  injected using the test session.  No network, no ``MissingGreenlet``.
* Factory fixtures for domain objects (customer, pizza, order).
"""

from collections.abc import AsyncIterator
from datetime import UTC, datetime

import httpx
import pytest
from httpx import ASGITransport
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from fired_up_pizza.api.app import create_app
from fired_up_pizza.api.providers import (
    get_customer_service,
    get_loyalty_service,
    get_order_service,
    get_pizza_service,
)
from fired_up_pizza.db.base import Base
from fired_up_pizza.db.models.customer import Customer
from fired_up_pizza.db.models.order import Order, OrderItem, OrderStatus
from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.customer import CustomerRepository
from fired_up_pizza.db.repositories.loyalty import (
    LoyaltyAccountRepository,
    LoyaltyTransactionRepository,
)
from fired_up_pizza.db.repositories.order import OrderItemRepository, OrderRepository
from fired_up_pizza.db.repositories.pizza import PizzaRepository
from fired_up_pizza.services.customer_service import CustomerService
from fired_up_pizza.services.loyalty_service import LoyaltyService
from fired_up_pizza.services.order_service import OrderService
from fired_up_pizza.services.pizza_service import PizzaService


class _NoCopy:
    """Wrapper that prevents deep-copying of the stored value.

    Pydantic's ``smart_deepcopy`` tries to deep-copy dependency overrides,
    which fails on SQLAlchemy ``AsyncSession`` objects.  This wrapper
    returns itself on ``__deepcopy__``, breaking the copy chain.
    """

    def __init__(self, value: object) -> None:
        self._value = value

    def __call__(self) -> object:
        return self._value

    def __deepcopy__(self, memo: dict) -> "_NoCopy":
        return self


@pytest.fixture
async def _engine() -> AsyncIterator[object]:
    """Create an in-memory SQLite engine with schema created per test."""
    engine = create_async_engine("sqlite+aiosqlite://", echo=False)

    @event.listens_for(engine.sync_engine, "connect")
    def _set_sqlite_pragma(dbapi_connection: object, _: object) -> None:
        import sqlite3

        if isinstance(dbapi_connection, sqlite3.Connection):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest.fixture
async def session(_engine: object) -> AsyncIterator[AsyncSession]:
    """Create an in-memory SQLite session from the shared engine."""
    factory = async_sessionmaker(
        bind=_engine,  # type: ignore[arg-type]
        class_=AsyncSession,
        expire_on_commit=False,
    )
    async with factory() as s:
        yield s


@pytest.fixture
async def client(_engine: object) -> AsyncIterator[httpx.AsyncClient]:
    """Create an ``httpx.AsyncClient`` over ``ASGITransport``.

    Injects real services wired to a test session from the shared engine.
    Uses ``_NoCopy`` wrappers to prevent Pydantic's ``smart_deepcopy``
    from trying to deep-copy the ``AsyncSession``.
    """
    factory = async_sessionmaker(
        bind=_engine,  # type: ignore[arg-type]
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with factory() as test_session:
        repos = _build_repos(test_session)
        services = _build_services(repos)

        app = create_app()
        app.dependency_overrides[get_customer_service] = _NoCopy(services["customer"])
        app.dependency_overrides[get_pizza_service] = _NoCopy(services["pizza"])
        app.dependency_overrides[get_order_service] = _NoCopy(services["order"])
        app.dependency_overrides[get_loyalty_service] = _NoCopy(services["loyalty"])

        transport = ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
            yield ac


def _build_repos(session: AsyncSession) -> dict:
    """Build all repositories bound to the given session."""
    return {
        "customer": CustomerRepository(session),
        "pizza": PizzaRepository(session),
        "order": OrderRepository(session),
        "order_item": OrderItemRepository(session),
        "loyalty_account": LoyaltyAccountRepository(session),
        "loyalty_txn": LoyaltyTransactionRepository(session),
    }


def _build_services(repos: dict) -> dict:
    """Build all services from the given repositories."""
    return {
        "customer": CustomerService(repos["customer"]),
        "pizza": PizzaService(repos["pizza"]),
        "order": OrderService(
            repos["order"],
            repos["order_item"],
            repos["loyalty_account"],
        ),
        "loyalty": LoyaltyService(
            repos["loyalty_account"],
            repos["loyalty_txn"],
        ),
    }


# -- Factory fixtures -----------------------------------------------------------


@pytest.fixture
def pizza_data() -> dict:
    """Return default pizza creation data."""
    return {
        "name": "Margherita",
        "description": "Classic cheese and tomato",
        "base_price_cents": 1299,
    }


@pytest.fixture
def customer_data() -> dict:
    """Return default customer creation data."""
    return {"name": "Alice", "email": "alice@example.com"}


@pytest.fixture
async def created_customer(session: AsyncSession) -> Customer:
    """Create and return a persisted customer."""
    customer = Customer(name="Alice", email="alice@example.com")
    session.add(customer)
    await session.flush()
    await session.refresh(customer)
    return customer


@pytest.fixture
async def created_pizza(session: AsyncSession) -> Pizza:
    """Create and return a persisted pizza."""
    pizza = Pizza(
        name="Margherita",
        description="Classic cheese and tomato",
        base_price_cents=1299,
    )
    session.add(pizza)
    await session.flush()
    await session.refresh(pizza)
    return pizza


@pytest.fixture
async def created_order(
    session: AsyncSession, created_customer: Customer, created_pizza: Pizza
) -> Order:
    """Create and return a persisted order with one item."""
    now = datetime.now(UTC)
    order = Order(
        customer_id=created_customer.id,
        status=OrderStatus.PLACED,
        total_cents=2598,
        placed_at=now,
    )
    session.add(order)
    await session.flush()
    await session.refresh(order)

    item = OrderItem(
        order_id=order.id,
        pizza_id=created_pizza.id,
        quantity=2,
        unit_price_cents=1299,
    )
    session.add(item)
    await session.flush()
    await session.refresh(item)

    await session.refresh(order)
    return order
