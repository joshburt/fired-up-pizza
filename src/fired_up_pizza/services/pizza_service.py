"""Pizza service — aggregate root for menu management."""

from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.pizza import PizzaRepository
from fired_up_pizza.errors import ConflictError, NotFoundError


class PizzaService:
    """Encapsulates pizza menu business logic.

    Parameters
    ----------
    pizza_repo : PizzaRepository
    """

    def __init__(self, pizza_repo: PizzaRepository) -> None:
        self._pizza_repo = pizza_repo

    async def create_pizza(
        self, name: str, description: str | None, base_price_cents: int
    ) -> Pizza:
        """Add a new pizza to the menu.

        Parameters
        ----------
        name : str
        description : str | None
        base_price_cents : int

        Returns
        -------
        Pizza

        Raises
        ------
        ConflictError
            If a pizza with this name already exists.
        """
        existing = await self._pizza_repo.get_by_name(name)
        if existing is not None:
            raise ConflictError(f"Pizza '{name}' already exists")
        pizza = Pizza(
            name=name,
            description=description,
            base_price_cents=base_price_cents,
        )
        return await self._pizza_repo.add(pizza)

    async def get_pizza(self, pizza_id: int) -> Pizza:
        """Retrieve a pizza by ID.

        Parameters
        ----------
        pizza_id : int

        Returns
        -------
        Pizza

        Raises
        ------
        NotFoundError
            If no pizza with this ID exists.
        """
        pizza = await self._pizza_repo.get(pizza_id)
        if pizza is None:
            raise NotFoundError(f"Pizza {pizza_id} not found")
        return pizza

    async def list_pizzas(
        self, *, limit: int | None = None, offset: int = 0
    ) -> list[Pizza]:
        """List pizzas with pagination.

        Parameters
        ----------
        limit : int | None
        offset : int

        Returns
        -------
        list[Pizza]
        """
        return list(await self._pizza_repo.list(limit=limit, offset=offset))
