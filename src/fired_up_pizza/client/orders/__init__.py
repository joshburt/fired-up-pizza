"""Orders sub-client."""

from __future__ import annotations

from typing import Any

from fired_up_pizza.client._shared.transport import Transport


class OrdersClient:
    """Sub-client for order API operations.

    Parameters
    ----------
    transport : Transport
    """

    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    async def create(
        self,
        customer_id: int,
        items: list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Place a new order.

        Parameters
        ----------
        customer_id : int
        items : list[dict[str, Any]]

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.post(
            "/v1/orders",
            json={"customer_id": customer_id, "items": items},
        )
        return response.json()  # type: ignore[no-any-return]

    async def get(self, order_id: int) -> dict[str, Any]:
        """Retrieve an order by ID.

        Parameters
        ----------
        order_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.get(f"/v1/orders/{order_id}")
        return response.json()  # type: ignore[no-any-return]

    async def list(
        self, limit: int | None = None, offset: int = 0
    ) -> list[dict[str, Any]]:
        """List orders with pagination.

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
        response = await self._transport.get("/v1/orders", params=params)
        return response.json()  # type: ignore[no-any-return]

    async def update_status(self, order_id: int, status: str) -> dict[str, Any]:
        """Update the status of an order.

        Parameters
        ----------
        order_id : int
        status : str

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.patch(
            f"/v1/orders/{order_id}/status",
            json={"status": status},
        )
        return response.json()  # type: ignore[no-any-return]


__all__ = ["OrdersClient"]
