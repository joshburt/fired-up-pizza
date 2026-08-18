"""Top-level client facade for the Fired Up Pizza API.

Usage::

    from fired_up_pizza.client import AppClient

    client = AppClient(base_url="http://localhost:8000", api_key="...")
    pizzas = await client.pizzas.list()
"""

from __future__ import annotations

from fired_up_pizza.client._shared.config import ClientConfig
from fired_up_pizza.client._shared.transport import Transport
from fired_up_pizza.client.customers import CustomersClient
from fired_up_pizza.client.loyalty import LoyaltyClient
from fired_up_pizza.client.orders import OrdersClient
from fired_up_pizza.client.pizzas import PizzasClient


class AppClient:
    """Top-level facade exposing domain sub-clients as lazy properties.

    All sub-clients share one ``Transport`` instance.

    Parameters
    ----------
    base_url : str
        Base URL of the API (e.g. ``http://localhost:8000``).
    api_key : str | None
        Optional API key for authenticated requests.
    timeout : float
        Request timeout in seconds.  Defaults to 30.0.
    max_retries : int
        Maximum retries for retryable failures.  Defaults to 3.
    """

    def __init__(
        self,
        base_url: str,
        api_key: str | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
    ) -> None:
        self._config = ClientConfig(
            base_url=base_url,
            api_key=api_key,
            timeout=timeout,
            max_retries=max_retries,
        )
        self._transport: Transport | None = None
        self._customers: CustomersClient | None = None
        self._pizzas: PizzasClient | None = None
        self._orders: OrdersClient | None = None
        self._loyalty: LoyaltyClient | None = None

    @property
    def _get_transport(self) -> Transport:
        if self._transport is None:
            self._transport = Transport(self._config)
        return self._transport

    @property
    def customers(self) -> CustomersClient:
        """Access the customers API."""
        if self._customers is None:
            self._customers = CustomersClient(self._get_transport)
        return self._customers

    @property
    def pizzas(self) -> PizzasClient:
        """Access the pizzas/menu API."""
        if self._pizzas is None:
            self._pizzas = PizzasClient(self._get_transport)
        return self._pizzas

    @property
    def orders(self) -> OrdersClient:
        """Access the orders API."""
        if self._orders is None:
            self._orders = OrdersClient(self._get_transport)
        return self._orders

    @property
    def loyalty(self) -> LoyaltyClient:
        """Access the loyalty API."""
        if self._loyalty is None:
            self._loyalty = LoyaltyClient(self._get_transport)
        return self._loyalty

    async def close(self) -> None:
        """Close the underlying HTTP transport."""
        if self._transport is not None:
            await self._transport.close()
