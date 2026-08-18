"""Unit tests for ``PizzaService``.

Tests service logic against an in-memory fake repository.  No database,
no HTTP, no filesystem.
"""

from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.pizza import PizzaRepository
from fired_up_pizza.errors import ConflictError, NotFoundError
from fired_up_pizza.services.pizza_service import PizzaService


class _FakePizzaRepo(PizzaRepository):
    """In-memory fake for PizzaRepository."""

    def __init__(self) -> None:
        super().__init__(None)  # type: ignore[arg-type]
        self._pizzas: dict[int, Pizza] = {}
        self._next_id = 1

    async def get(self, entity_id: int) -> Pizza | None:
        return self._pizzas.get(entity_id)

    async def get_by_name(self, name: str) -> Pizza | None:
        for p in self._pizzas.values():
            if p.name == name:
                return p
        return None

    async def add(self, entity: Pizza) -> Pizza:
        entity.id = self._next_id
        self._next_id += 1
        self._pizzas[entity.id] = entity
        return entity

    async def list(  # type: ignore[override]
        self,
        *,
        limit: int | None = None,
        offset: int = 0,
    ) -> list[Pizza]:
        vals = list(self._pizzas.values())
        if limit is not None:
            vals = vals[offset : offset + limit]
        else:
            vals = vals[offset:]
        return vals


async def test_create_pizza_succeeds() -> None:
    """Creating a new pizza should return the pizza with an ID."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    pizza = await service.create_pizza(
        name="Margherita", description="Classic", base_price_cents=1299
    )

    assert pizza.id is not None
    assert pizza.name == "Margherita"
    assert pizza.base_price_cents == 1299


async def test_create_pizza_duplicate_name_raises_conflict() -> None:
    """Creating a pizza with a duplicate name should raise ConflictError."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    await service.create_pizza(
        name="Margherita", description="Classic", base_price_cents=1299
    )

    import pytest

    with pytest.raises(ConflictError, match="already exists"):
        await service.create_pizza(
            name="Margherita", description="Duplicate", base_price_cents=999
        )


async def test_get_pizza_returns_matching() -> None:
    """Getting a pizza by ID should return the matching pizza."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    created = await service.create_pizza(
        name="Margherita", description="Classic", base_price_cents=1299
    )
    fetched = await service.get_pizza(created.id)

    assert fetched.id == created.id
    assert fetched.name == "Margherita"


async def test_get_pizza_not_found_raises_not_found() -> None:
    """Getting a non-existent pizza should raise NotFoundError."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    import pytest

    with pytest.raises(NotFoundError, match="not found"):
        await service.get_pizza(999)


async def test_list_pizzas_returns_all() -> None:
    """Listing pizzas should return all created pizzas."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    await service.create_pizza(
        name="Margherita", description="Classic", base_price_cents=1299
    )
    await service.create_pizza(
        name="Pepperoni", description="Spicy", base_price_cents=1499
    )

    pizzas = await service.list_pizzas()
    assert len(pizzas) == 2


async def test_pizza_create_without_description() -> None:
    """Creating a pizza without a description should succeed."""
    repo = _FakePizzaRepo()
    service = PizzaService(repo)

    pizza = await service.create_pizza(
        name="Plain", description=None, base_price_cents=999
    )
    assert pizza.name == "Plain"
    assert pizza.description is None
