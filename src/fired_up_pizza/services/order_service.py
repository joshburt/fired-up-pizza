"""Order service — aggregate root for order lifecycle.

Encapsulates order creation (including line items), status transitions,
and loyalty point earning.
"""

from fired_up_pizza.db.models.order import Order, OrderItem, OrderStatus
from fired_up_pizza.db.models.pizza import Pizza
from fired_up_pizza.db.repositories.loyalty import LoyaltyAccountRepository
from fired_up_pizza.db.repositories.order import OrderItemRepository, OrderRepository
from fired_up_pizza.errors import NotFoundError, ValidationError


class OrderService:
    """Encapsulates order business logic.

    Parameters
    ----------
    order_repo : OrderRepository
    order_item_repo : OrderItemRepository
    loyalty_account_repo : LoyaltyAccountRepository
    """

    def __init__(
        self,
        order_repo: OrderRepository,
        order_item_repo: OrderItemRepository,
        loyalty_account_repo: LoyaltyAccountRepository,
    ) -> None:
        self._order_repo = order_repo
        self._order_item_repo = order_item_repo
        self._loyalty_account_repo = loyalty_account_repo

    async def create_order(
        self,
        customer_id: int,
        items: list[dict[str, object]],
    ) -> Order:
        """Place a new order with line items.

        Parameters
        ----------
        customer_id : int
        items : list[dict]
            Each dict must have ``pizza_id`` and ``quantity`` keys.
            ``unit_price_cents`` is optional; if omitted, the pizza's
            ``base_price_cents`` is used.

        Returns
        -------
        Order

        Raises
        ------
        ValidationError
            If no items are provided.
        NotFoundError
            If the customer, or a referenced pizza, does not exist.
        """
        if not items:
            raise ValidationError("Order must have at least one item")

        total_cents = 0
        order_items: list[OrderItem] = []

        for item_data in items:
            pizza_id = int(item_data["pizza_id"])  # type: ignore[call-overload]
            quantity = int(item_data["quantity"])  # type: ignore[call-overload]
            raw_unit_price = item_data.get("unit_price_cents")

            pizza = await self._order_repo._session.get(Pizza, pizza_id)
            if pizza is None:
                raise NotFoundError(f"Pizza {pizza_id} not found")

            if raw_unit_price is not None:
                unit_price = int(raw_unit_price)  # type: ignore[call-overload]
            else:
                unit_price = pizza.base_price_cents

            line_total = unit_price * quantity
            total_cents += line_total

            order_items.append(
                OrderItem(
                    pizza_id=pizza_id,
                    quantity=quantity,
                    unit_price_cents=unit_price,
                )
            )

        order = Order(
            customer_id=customer_id,
            status=OrderStatus.PLACED,
            total_cents=total_cents,
            items=order_items,
        )

        created = await self._order_repo.add(order)

        # Award loyalty points: 1 point per whole dollar of total_cents
        points_earned = total_cents // 100
        if points_earned > 0:
            account = await self._loyalty_account_repo.get_by_customer_id(customer_id)
            if account is not None:
                account.points_balance += points_earned
                await self._loyalty_account_repo.update(account)

        return created

    async def get_order(self, order_id: int) -> Order:
        """Retrieve an order by ID.

        Parameters
        ----------
        order_id : int

        Returns
        -------
        Order

        Raises
        ------
        NotFoundError
        """
        order = await self._order_repo.get(order_id)
        if order is None:
            raise NotFoundError(f"Order {order_id} not found")
        return order

    async def list_orders(
        self, *, limit: int | None = None, offset: int = 0
    ) -> list[Order]:
        """List orders with pagination.

        Parameters
        ----------
        limit : int | None
        offset : int

        Returns
        -------
        list[Order]
        """
        return list(await self._order_repo.list(limit=limit, offset=offset))

    async def update_order_status(
        self, order_id: int, new_status: OrderStatus
    ) -> Order:
        """Transition an order to a new status.

        Parameters
        ----------
        order_id : int
        new_status : OrderStatus

        Returns
        -------
        Order

        Raises
        ------
        NotFoundError
        """
        order = await self._order_repo.get(order_id)
        if order is None:
            raise NotFoundError(f"Order {order_id} not found")
        order.status = new_status
        return await self._order_repo.update(order)
