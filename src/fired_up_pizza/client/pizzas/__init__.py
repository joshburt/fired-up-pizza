"""Pizzas sub-client."""

from __future__ import annotations

from typing import Any

from fired_up_pizza.client._shared.transport import Transport


class PizzasClient:
    """Sub-client for pizza menu API operations.

    Parameters
    ----------
    transport : Transport
    """

    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    async def create(
        self,
        name: str,
        base_price_cents: int,
        description: str | None = None,
    ) -> dict[str, Any]:
        """Add a new pizza to the menu.

        Parameters
        ----------
        name : str
        base_price_cents : int
        description : str | None

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.post(
            "/v1/pizzas",
            json={
                "name": name,
                "description": description,
                "base_price_cents": base_price_cents,
            },
        )
        return response.json()  # type: ignore[no-any-return]

    async def get(self, pizza_id: int) -> dict[str, Any]:
        """Retrieve a pizza by ID.

        Parameters
        ----------
        pizza_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.get(f"/v1/pizzas/{pizza_id}")
        return response.json()  # type: ignore[no-any-return]

    async def list(
        self, limit: int | None = None, offset: int = 0
    ) -> list[dict[str, Any]]:
        """List pizzas with pagination.

        Parameters
        ----------
        limit : int | None
        offset : int

        Returns
        -------
        list[dict[str, Any]]
        """
        params: dict[str, str | int] = {"offset": offset}
        if limit is not None:
            params["limit"] = limit
        response = await self._transport.get("/v1/pizzas", params=params)
        return response.json()  # type: ignore[no-any-return]


__all__ = ["PizzasClient"]
