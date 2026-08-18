"""Customer REST routes."""

from fastapi import APIRouter

from fired_up_pizza.api.providers import CustomerServiceDep
from fired_up_pizza.api.schemas.customer import CustomerCreate, CustomerRead

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerRead, status_code=201)
async def create_customer(
    body: CustomerCreate,
    service: CustomerServiceDep,
) -> CustomerRead:
    """Register a new customer."""
    customer = await service.create_customer(
        name=body.name,
        email=body.email,
    )
    return customer  # type: ignore[return-value]


@router.get("/{customer_id}", response_model=CustomerRead)
async def read_customer(
    customer_id: int,
    service: CustomerServiceDep,
) -> CustomerRead:
    """Retrieve a customer by ID."""
    return await service.get_customer(customer_id)  # type: ignore[return-value]


@router.get("", response_model=list[CustomerRead])
async def list_customers(
    service: CustomerServiceDep,
    limit: int | None = None,
    offset: int = 0,
) -> list[CustomerRead]:
    """List all customers with optional pagination."""
    return await service.list_customers(limit=limit, offset=offset)  # type: ignore[return-value]
