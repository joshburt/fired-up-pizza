"""Pizza REST routes."""

from fastapi import APIRouter

from fired_up_pizza.api.providers import PizzaServiceDep
from fired_up_pizza.api.schemas.pizza import PizzaCreate, PizzaRead

router = APIRouter(prefix="/pizzas", tags=["pizzas"])


@router.post("", response_model=PizzaRead, status_code=201)
async def create_pizza(
    body: PizzaCreate,
    service: PizzaServiceDep,
) -> PizzaRead:
    """Add a new pizza to the menu."""
    pizza = await service.create_pizza(
        name=body.name,
        description=body.description,
        base_price_cents=body.base_price_cents,
    )
    return pizza  # type: ignore[return-value]


@router.get("/{pizza_id}", response_model=PizzaRead)
async def read_pizza(
    pizza_id: int,
    service: PizzaServiceDep,
) -> PizzaRead:
    """Retrieve a pizza by ID."""
    return await service.get_pizza(pizza_id)  # type: ignore[return-value]


@router.get("", response_model=list[PizzaRead])
async def list_pizzas(
    service: PizzaServiceDep,
    limit: int | None = None,
    offset: int = 0,
) -> list[PizzaRead]:
    """List all pizzas with optional pagination."""
    return await service.list_pizzas(limit=limit, offset=offset)  # type: ignore[return-value]
