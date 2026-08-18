"""Integration tests for repositories against in-memory SQLite.

Tests generic ``BaseRepository`` CRUD operations and each entity
repository's specific queries.
"""

from collections.abc import Sequence

import pytest

from fired_up_pizza.db.models.customer import Customer
from fired_up_pizza.db.models.loyalty import LoyaltyAccount, LoyaltyTransaction
from fired_up_pizza.db.models.order import Order, OrderStatus
from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.customer import CustomerRepository
from fired_up_pizza.db.repositories.loyalty import (
    LoyaltyAccountRepository,
    LoyaltyTransactionRepository,
)
from fired_up_pizza.db.repositories.order import OrderRepository
from fired_up_pizza.db.repositories.pizza import PizzaRepository

# -- BaseRepository CRUD --------------------------------------------------------


@pytest.mark.asyncio
async def test_add_and_get_customer(session: object) -> None:
    """Adding a customer then getting it by ID should return the same entity."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = Customer(name="Alice", email="alice@example.com")
    created = await repo.add(customer)
    assert created.id is not None

    fetched = await repo.get(created.id)
    assert fetched is not None
    assert fetched.name == "Alice"
    assert fetched.email == "alice@example.com"


@pytest.mark.asyncio
async def test_get_nonexistent_returns_none(session: object) -> None:
    """Getting a non-existent entity should return None."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    result = await repo.get(999)
    assert result is None


@pytest.mark.asyncio
async def test_list_returns_all(session: object) -> None:
    """Listing should return all entities."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    await repo.add(Customer(name="Alice", email="alice@example.com"))
    await repo.add(Customer(name="Bob", email="bob@example.com"))

    results = await repo.list()
    assert len(results) == 2


@pytest.mark.asyncio
async def test_list_respects_pagination(session: object) -> None:
    """Listing should respect limit and offset."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    for i in range(5):
        await repo.add(Customer(name=f"User {i}", email=f"user{i}@example.com"))

    results = await repo.list(limit=2, offset=1)
    assert len(results) == 2


@pytest.mark.asyncio
async def test_update_persists_changes(session: object) -> None:
    """Updating an entity should persist changes."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = await repo.add(Customer(name="Alice", email="alice@example.com"))

    customer.name = "Alice Updated"
    updated = await repo.update(customer)
    assert updated.name == "Alice Updated"

    fetched = await repo.get(customer.id)
    assert fetched is not None
    assert fetched.name == "Alice Updated"


@pytest.mark.asyncio
async def test_delete_removes_entity(session: object) -> None:
    """Deleting an entity by ID should remove it."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = await repo.add(Customer(name="Alice", email="alice@example.com"))

    deleted = await repo.delete(customer.id)
    assert deleted is True

    fetched = await repo.get(customer.id)
    assert fetched is None


@pytest.mark.asyncio
async def test_delete_nonexistent_returns_false(session: object) -> None:
    """Deleting a non-existent entity should return False."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    result = await repo.delete(999)
    assert result is False


@pytest.mark.asyncio
async def test_count_returns_total(session: object) -> None:
    """Counting should return the total number of entities."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    await repo.add(Customer(name="Alice", email="alice@example.com"))
    await repo.add(Customer(name="Bob", email="bob@example.com"))

    count = await repo.count()
    assert count == 2


# -- Entity-specific queries ----------------------------------------------------


@pytest.mark.asyncio
async def test_customer_get_by_email(session: object) -> None:
    """Getting a customer by email should return the matching customer."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    await repo.add(Customer(name="Alice", email="alice@example.com"))

    customer = await repo.get_by_email("alice@example.com")
    assert customer is not None
    assert customer.name == "Alice"


@pytest.mark.asyncio
async def test_customer_get_by_email_nonexistent(session: object) -> None:
    """Getting a customer by a non-existent email should return None."""
    repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = await repo.get_by_email("nobody@example.com")
    assert customer is None


@pytest.mark.asyncio
async def test_pizza_get_by_name(session: object) -> None:
    """Getting a pizza by name should return the matching pizza."""
    repo = PizzaRepository(session)  # type: ignore[arg-type]
    await repo.add(
        Pizza(name="Margherita", description="Classic", base_price_cents=1299)
    )

    pizza = await repo.get_by_name("Margherita")
    assert pizza is not None
    assert pizza.base_price_cents == 1299


@pytest.mark.asyncio
async def test_order_list_by_customer(session: object) -> None:
    """Listing orders by customer should return only that customer's orders."""
    customer_repo = CustomerRepository(session)  # type: ignore[arg-type]
    order_repo = OrderRepository(session)  # type: ignore[arg-type]

    c1 = await customer_repo.add(Customer(name="Alice", email="alice@example.com"))
    c2 = await customer_repo.add(Customer(name="Bob", email="bob@example.com"))

    await order_repo.add(
        Order(customer_id=c1.id, status=OrderStatus.PLACED, total_cents=1000)
    )
    await order_repo.add(
        Order(customer_id=c2.id, status=OrderStatus.PLACED, total_cents=2000)
    )
    await order_repo.add(
        Order(customer_id=c1.id, status=OrderStatus.PLACED, total_cents=1500)
    )

    alice_orders: Sequence[Order] = await order_repo.list_by_customer(c1.id)
    assert len(alice_orders) == 2

    bob_orders = await order_repo.list_by_customer(c2.id)
    assert len(bob_orders) == 1


@pytest.mark.asyncio
async def test_loyalty_account_get_by_customer_id(session: object) -> None:
    """Getting a loyalty account by customer ID should return the matching account."""
    customer_repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = await customer_repo.add(
        Customer(name="Alice", email="alice@example.com")
    )

    account_repo = LoyaltyAccountRepository(session)  # type: ignore[arg-type]
    await account_repo.add(LoyaltyAccount(customer_id=customer.id, points_balance=100))

    account = await account_repo.get_by_customer_id(customer.id)
    assert account is not None
    assert account.points_balance == 100


@pytest.mark.asyncio
async def test_loyalty_transaction_list_by_account(session: object) -> None:
    """Listing transactions by account should return only that account's transactions."""
    customer_repo = CustomerRepository(session)  # type: ignore[arg-type]
    customer = await customer_repo.add(
        Customer(name="Alice", email="alice@example.com")
    )

    account_repo = LoyaltyAccountRepository(session)  # type: ignore[arg-type]
    account = await account_repo.add(
        LoyaltyAccount(customer_id=customer.id, points_balance=0)
    )

    txn_repo = LoyaltyTransactionRepository(session)  # type: ignore[arg-type]
    await txn_repo.add(
        LoyaltyTransaction(
            loyalty_account_id=account.id, points_delta=100, reason="Order #1"
        )
    )
    await txn_repo.add(
        LoyaltyTransaction(
            loyalty_account_id=account.id, points_delta=50, reason="Order #2"
        )
    )

    txns = await txn_repo.list_by_account(account.id)
    assert len(txns) == 2
