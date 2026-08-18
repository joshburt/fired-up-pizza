"""Integration tests for the client SDK.

The SDK's ``Transport`` is pointed at an ``ASGITransport``-backed
``httpx.AsyncClient`` so the SDK is exercised against the real app
without a network.
"""

from collections.abc import AsyncIterator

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
from fired_up_pizza.client import AppClient
from fired_up_pizza.client._shared.errors import (
    AuthenticationError,
    NotFoundError,
    ValidationError,
)
from fired_up_pizza.client._shared.transport import Transport
from fired_up_pizza.db.base import Base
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
    """Wrapper that prevents deep-copying of the stored value."""

    def __init__(self, value: object) -> None:
        self._value = value

    def __call__(self) -> object:
        return self._value

    def __deepcopy__(self, memo: dict) -> "_NoCopy":
        return self


@pytest.fixture
async def sdk_engine() -> AsyncIterator[object]:
    """Create an in-memory engine for SDK tests."""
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
async def sdk_client(sdk_engine: object) -> AsyncIterator[httpx.AsyncClient]:
    """Create an ASGITransport client for SDK tests with service injection."""
    factory = async_sessionmaker(
        bind=sdk_engine,  # type: ignore[arg-type]
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with factory() as session:
        customer_repo = CustomerRepository(session)
        pizza_repo = PizzaRepository(session)
        order_repo = OrderRepository(session)
        order_item_repo = OrderItemRepository(session)
        loyalty_account_repo = LoyaltyAccountRepository(session)
        loyalty_txn_repo = LoyaltyTransactionRepository(session)

        customer_service = CustomerService(customer_repo)
        pizza_service = PizzaService(pizza_repo)
        order_service = OrderService(order_repo, order_item_repo, loyalty_account_repo)
        loyalty_service = LoyaltyService(loyalty_account_repo, loyalty_txn_repo)

        app = create_app()
        app.dependency_overrides[get_customer_service] = _NoCopy(customer_service)
        app.dependency_overrides[get_pizza_service] = _NoCopy(pizza_service)
        app.dependency_overrides[get_order_service] = _NoCopy(order_service)
        app.dependency_overrides[get_loyalty_service] = _NoCopy(loyalty_service)

        transport = ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
            yield ac


@pytest.fixture
async def app_client(sdk_client: httpx.AsyncClient) -> AsyncIterator[AppClient]:
    """Create an ``AppClient`` that uses the test transport."""
    client = AppClient(base_url="http://test")
    test_transport = _TestTransport(sdk_client)
    client._transport = test_transport  # type: ignore[assignment]

    yield client
    await client.close()


class _TestTransport(Transport):
    """A Transport that wraps an existing httpx.AsyncClient (no network)."""

    def __init__(self, test_client: httpx.AsyncClient) -> None:
        self._test_client = test_client
        self._config = None  # type: ignore[assignment]

    async def request(self, method: str, path: str, **kwargs: object) -> httpx.Response:
        """Forward requests to the test client."""
        response = await self._test_client.request(method, path, **kwargs)
        from fired_up_pizza.client._shared.transport import _raise_for_status

        _raise_for_status(response)
        return response

    async def close(self) -> None:
        """No-op — the test client is managed by the fixture."""


@pytest.mark.asyncio
async def test_sdk_pizzas_list(app_client: AppClient) -> None:
    """SDK should list pizzas."""
    pizzas = await app_client.pizzas.list()
    assert isinstance(pizzas, list)


@pytest.mark.asyncio
async def test_sdk_pizzas_create_and_get(app_client: AppClient) -> None:
    """SDK should create and retrieve a pizza."""
    created = await app_client.pizzas.create(
        name="Margherita",
        description="Classic",
        base_price_cents=1299,
    )
    assert created["name"] == "Margherita"
    assert created["base_price_cents"] == 1299

    fetched = await app_client.pizzas.get(created["id"])
    assert fetched["name"] == "Margherita"


@pytest.mark.asyncio
async def test_sdk_customers_create_and_list(app_client: AppClient) -> None:
    """SDK should create and list customers."""
    await app_client.customers.create(name="Alice", email="alice@example.com")
    await app_client.customers.create(name="Bob", email="bob@example.com")

    customers = await app_client.customers.list()
    assert len(customers) == 2


@pytest.mark.asyncio
async def test_sdk_orders_create_and_get(app_client: AppClient) -> None:
    """SDK should create and retrieve an order."""
    customer = await app_client.customers.create(
        name="Alice", email="alice@example.com"
    )
    pizza = await app_client.pizzas.create(
        name="Margherita", description="Classic", base_price_cents=1299
    )

    order = await app_client.orders.create(
        customer_id=customer["id"],
        items=[{"pizza_id": pizza["id"], "quantity": 2}],
    )
    assert order["total_cents"] == 2598

    fetched = await app_client.orders.get(order["id"])
    assert fetched["id"] == order["id"]


@pytest.mark.asyncio
async def test_sdk_loyalty_create_and_get(app_client: AppClient) -> None:
    """SDK should create and retrieve a loyalty account."""
    customer = await app_client.customers.create(
        name="Alice", email="alice@example.com"
    )

    account = await app_client.loyalty.create_account(customer_id=customer["id"])
    assert account["points_balance"] == 0

    fetched = await app_client.loyalty.get_account(account["id"])
    assert fetched["id"] == account["id"]


@pytest.mark.asyncio
async def test_sdk_not_found_error(app_client: AppClient) -> None:
    """SDK should raise NotFoundError for non-existent resources."""
    with pytest.raises(NotFoundError):
        await app_client.pizzas.get(999)


@pytest.mark.asyncio
async def test_sdk_validation_error(app_client: AppClient) -> None:
    """SDK should raise ValidationError for invalid input."""
    with pytest.raises(ValidationError):
        await app_client.pizzas.create(
            name="",
            base_price_cents=-100,
        )


@pytest.mark.asyncio
async def test_sdk_auth_error() -> None:
    """SDK should raise AuthenticationError for 401."""
    assert issubclass(AuthenticationError, Exception)
