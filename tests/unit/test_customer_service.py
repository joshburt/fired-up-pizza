"""Unit tests for ``CustomerService``.

Tests service logic against an in-memory fake repository.  No database,
no HTTP, no filesystem.
"""

from fired_up_pizza.db.models.customer import Customer
from fired_up_pizza.db.repositories.customer import CustomerRepository
from fired_up_pizza.errors import ConflictError, NotFoundError
from fired_up_pizza.services.customer_service import CustomerService


class _FakeCustomerRepo(CustomerRepository):
    """In-memory fake for CustomerRepository."""

    def __init__(self) -> None:
        super().__init__(None)  # type: ignore[arg-type]
        self._customers: dict[int, Customer] = {}
        self._next_id = 1

    async def get(self, entity_id: int) -> Customer | None:
        return self._customers.get(entity_id)

    async def get_by_email(self, email: str) -> Customer | None:
        for c in self._customers.values():
            if c.email == email:
                return c
        return None

    async def add(self, entity: Customer) -> Customer:
        entity.id = self._next_id
        self._next_id += 1
        self._customers[entity.id] = entity
        return entity

    async def list(  # type: ignore[override]
        self,
        *,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Customer]:
        vals = list(self._customers.values())
        if limit is not None:
            vals = vals[offset : offset + limit]
        else:
            vals = vals[offset:]
        return vals


async def test_create_customer_succeeds() -> None:
    """Creating a new customer should return the customer with an ID."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    customer = await service.create_customer(name="Alice", email="alice@example.com")

    assert customer.id is not None
    assert customer.name == "Alice"
    assert customer.email == "alice@example.com"


async def test_create_customer_duplicate_email_raises_conflict() -> None:
    """Creating a customer with a duplicate email should raise ConflictError."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    await service.create_customer(name="Alice", email="alice@example.com")

    import pytest

    with pytest.raises(ConflictError, match="already exists"):
        await service.create_customer(name="Bob", email="alice@example.com")


async def test_get_customer_returns_matching() -> None:
    """Getting a customer by ID should return the matching customer."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    created = await service.create_customer(name="Alice", email="alice@example.com")
    fetched = await service.get_customer(created.id)

    assert fetched.id == created.id
    assert fetched.name == "Alice"


async def test_get_customer_not_found_raises_not_found() -> None:
    """Getting a non-existent customer should raise NotFoundError."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    import pytest

    with pytest.raises(NotFoundError, match="not found"):
        await service.get_customer(999)


async def test_list_customers_returns_all() -> None:
    """Listing customers should return all created customers."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    await service.create_customer(name="Alice", email="alice@example.com")
    await service.create_customer(name="Bob", email="bob@example.com")

    customers = await service.list_customers()
    assert len(customers) == 2


async def test_list_customers_respects_pagination() -> None:
    """Listing customers should respect limit and offset."""
    repo = _FakeCustomerRepo()
    service = CustomerService(repo)

    for i in range(5):
        await service.create_customer(name=f"User {i}", email=f"user{i}@example.com")

    customers = await service.list_customers(limit=2, offset=1)
    assert len(customers) == 2
