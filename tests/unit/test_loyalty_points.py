"""Unit tests for the loyalty points business rule.

The rule: 1 point per whole dollar of ``total_cents``.
This is a pure calculation — no DB, no HTTP, no filesystem.
"""

from unittest.mock import AsyncMock

from fired_up_pizza.db.models.loyalty import LoyaltyAccount
from fired_up_pizza.db.models.order import Order
from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.loyalty import LoyaltyAccountRepository
from fired_up_pizza.db.repositories.order import OrderItemRepository, OrderRepository
from fired_up_pizza.services.order_service import OrderService


class _FakeOrderRepo(OrderRepository):
    """In-memory fake for OrderRepository.

    The ``_session`` is a mock that handles ``.get(Pizza, pk)`` calls
    made by ``OrderService.create_order``, returning a stub pizza.
    """

    def __init__(self) -> None:
        self._session = AsyncMock()  # type: ignore[arg-type]
        self._orders: dict[int, Order] = {}
        self._next_id = 1

    async def get(self, entity_id: int) -> Order | None:
        return self._orders.get(entity_id)

    async def add(self, entity: Order) -> Order:
        entity.id = self._next_id
        self._next_id += 1
        self._orders[entity.id] = entity
        return entity


class _FakeOrderItemRepo(OrderItemRepository):
    """In-memory fake for OrderItemRepository."""

    def __init__(self) -> None:
        super().__init__(None)  # type: ignore[arg-type]


class _FakeLoyaltyRepo(LoyaltyAccountRepository):
    """In-memory fake for LoyaltyAccountRepository that tracks balance changes."""

    def __init__(self) -> None:
        super().__init__(None)  # type: ignore[arg-type]
        self._accounts: dict[int, LoyaltyAccount] = {}
        self._next_id = 1
        self.points_awarded: list[int] = []

    async def get_by_customer_id(self, customer_id: int) -> LoyaltyAccount | None:
        for acc in self._accounts.values():
            if acc.customer_id == customer_id:
                return acc
        return None

    async def get(self, entity_id: int) -> LoyaltyAccount | None:
        return self._accounts.get(entity_id)

    async def add(self, entity: LoyaltyAccount) -> LoyaltyAccount:
        entity.id = self._next_id
        self._next_id += 1
        self._accounts[entity.id] = entity
        return entity

    async def update(self, entity: LoyaltyAccount) -> LoyaltyAccount:
        self._accounts[entity.id] = entity
        return entity


async def _make_service(
    order_repo: _FakeOrderRepo | None = None,
    loyalty_repo: _FakeLoyaltyRepo | None = None,
) -> tuple[OrderService, _FakeOrderRepo, _FakeLoyaltyRepo]:
    """Build an OrderService with fake repositories."""
    fake_order = order_repo or _FakeOrderRepo()
    # Set up the mock session to return a stub pizza (required by
    # OrderService.create_order which always looks up the pizza, even
    # when unit_price_cents is explicitly provided).
    stub_pizza = Pizza(name="Stub", base_price_cents=0)
    stub_pizza.id = 1
    fake_order._session.get.return_value = stub_pizza  # type: ignore[attr-defined]
    fake_order_item = _FakeOrderItemRepo()
    fake_loyalty = loyalty_repo or _FakeLoyaltyRepo()
    service = OrderService(fake_order, fake_order_item, fake_loyalty)
    return service, fake_order, fake_loyalty


async def _setup_account(
    loyalty_repo: _FakeLoyaltyRepo, customer_id: int = 1
) -> LoyaltyAccount:
    """Create a loyalty account for a customer."""
    account = LoyaltyAccount(customer_id=customer_id, points_balance=0)
    return await loyalty_repo.add(account)


async def test_zero_total_cents_awards_zero_points() -> None:
    """An order with 0 total cents should award 0 loyalty points."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    # An order with 0 total_cents — the service creates the order but
    # points_earned = 0 // 100 = 0, so no points are awarded.
    await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 0}]
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 0


async def test_sub_dollar_total_awards_zero_points() -> None:
    """An order with 99 cents should award 0 loyalty points."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 99}]
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 0


async def test_exact_one_dollar_awards_one_point() -> None:
    """An order with exactly 100 cents (1 dollar) should award 1 point."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 100}]
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 1


async def test_sub_dollar_remainder_truncated() -> None:
    """An order with 199 cents should award 1 point (199 // 100 = 1)."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 199}]
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 1


async def test_large_total_awards_correct_points() -> None:
    """An order with 10000 cents ($100) should award 100 points."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 10000}]
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 100


async def test_multiple_items_summed_for_points() -> None:
    """An order with multiple items should sum their total_cents for points."""
    service, _, fake_loyalty = await _make_service()
    await _setup_account(fake_loyalty, customer_id=1)

    # Two items: 150 + 250 = 400 cents = 4 points
    await service.create_order(
        customer_id=1,
        items=[
            {"pizza_id": 1, "quantity": 1, "unit_price_cents": 150},
            {"pizza_id": 2, "quantity": 1, "unit_price_cents": 250},
        ],
    )

    account = await fake_loyalty.get_by_customer_id(1)
    assert account is not None
    assert account.points_balance == 4


async def test_no_loyalty_account_does_not_crash() -> None:
    """An order placed without a loyalty account should not crash."""
    service, _, _ = await _make_service()

    # Customer 1 has no loyalty account — service should still create the order
    order = await service.create_order(
        customer_id=1, items=[{"pizza_id": 1, "quantity": 1, "unit_price_cents": 1000}]
    )
    assert order is not None
    assert order.total_cents == 1000


async def test_empty_items_raises_validation_error() -> None:
    """An order with no items should raise ValidationError."""
    service, _, _ = await _make_service()

    import pytest as _pytest

    from fired_up_pizza.errors import ValidationError

    with _pytest.raises(ValidationError, match="at least one item"):
        await service.create_order(customer_id=1, items=[])
