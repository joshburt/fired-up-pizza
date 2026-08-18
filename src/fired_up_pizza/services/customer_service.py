"""Customer service — aggregate root for customer management."""

from fired_up_pizza.db.models.customer import Customer
from fired_up_pizza.db.repositories.customer import CustomerRepository
from fired_up_pizza.errors import ConflictError, NotFoundError


class CustomerService:
    """Encapsulates customer business logic."""

    def __init__(self, customer_repo: CustomerRepository) -> None:
        self._customer_repo = customer_repo

    async def create_customer(self, name: str, email: str) -> Customer:
        """Register a new customer."""
        existing = await self._customer_repo.get_by_email(email)
        if existing is not None:
            raise ConflictError(f"Customer with email '{email}' already exists")
        customer = Customer(name=name, email=email)
        return await self._customer_repo.add(customer)

    async def get_customer(self, customer_id: int) -> Customer:
        """Retrieve a customer by ID."""
        customer = await self._customer_repo.get(customer_id)
        if customer is None:
            raise NotFoundError(f"Customer {customer_id} not found")
        return customer

    async def list_customers(
        self, *, limit: int | None = None, offset: int = 0
    ) -> list[Customer]:
        """List customers with pagination."""
        return list(await self._customer_repo.list(limit=limit, offset=offset))
