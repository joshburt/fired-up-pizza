"""Loyalty REST routes."""

from fastapi import APIRouter

from fired_up_pizza.api.providers import LoyaltyServiceDep
from fired_up_pizza.api.schemas.loyalty import (
    LoyaltyAccountCreate,
    LoyaltyAccountRead,
)

router = APIRouter(prefix="/loyalty", tags=["loyalty"])


@router.post("/accounts", response_model=LoyaltyAccountRead, status_code=201)
async def create_loyalty_account(
    body: LoyaltyAccountCreate,
    service: LoyaltyServiceDep,
) -> LoyaltyAccountRead:
    """Create a new loyalty account for a customer."""
    return await service.create_account(customer_id=body.customer_id)  # type: ignore[return-value]


@router.get("/accounts/{account_id}", response_model=LoyaltyAccountRead)
async def read_loyalty_account(
    account_id: int,
    service: LoyaltyServiceDep,
) -> LoyaltyAccountRead:
    """Retrieve a loyalty account by ID."""
    return await service.get_account(account_id)  # type: ignore[return-value]


@router.get("/by-customer/{customer_id}", response_model=LoyaltyAccountRead)
async def read_loyalty_account_by_customer(
    customer_id: int,
    service: LoyaltyServiceDep,
) -> LoyaltyAccountRead:
    """Retrieve a loyalty account by customer ID."""
    return await service.get_account_by_customer(customer_id)  # type: ignore[return-value]
