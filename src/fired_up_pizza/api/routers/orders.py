"""Order REST routes."""

from fastapi import APIRouter

from fired_up_pizza.api.providers import OrderServiceDep
from fired_up_pizza.api.schemas.order import OrderCreate, OrderRead, OrderStatusUpdate

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderRead, status_code=201)
async def create_order(
    body: OrderCreate,
    service: OrderServiceDep,
) -> OrderRead:
    """Place a new order."""
    order = await service.create_order(
        customer_id=body.customer_id,
        items=[item.model_dump() for item in body.items],
    )
    return order  # type: ignore[return-value]


@router.get("/{order_id}", response_model=OrderRead)
async def read_order(
    order_id: int,
    service: OrderServiceDep,
) -> OrderRead:
    """Retrieve an order by ID."""
    return await service.get_order(order_id)  # type: ignore[return-value]


@router.get("", response_model=list[OrderRead])
async def list_orders(
    service: OrderServiceDep,
    limit: int | None = None,
    offset: int = 0,
) -> list[OrderRead]:
    """List all orders with optional pagination."""
    return await service.list_orders(limit=limit, offset=offset)  # type: ignore[return-value]


@router.patch("/{order_id}/status", response_model=OrderRead)
async def update_order_status(
    order_id: int,
    body: OrderStatusUpdate,
    service: OrderServiceDep,
) -> OrderRead:
    """Update the status of an order."""
    return await service.update_order_status(order_id, body.status)  # type: ignore[return-value]
