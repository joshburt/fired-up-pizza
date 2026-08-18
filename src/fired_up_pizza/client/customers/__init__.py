"""Customers sub-client."""

from __future__ import annotations

from typing import Any

from fired_up_pizza.client._shared.transport import Transport


class CustomersClient:
    """Sub-client for customer API operations.

    Parameters
    ----------
    transport : Transport
    """

    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    async def create(self, name: str, email: str) -> dict[str, Any]:
        """Register a new customer.

        Parameters
        ----------
        name : str
        email : str

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.post(
            "/v1/customers",
            json={"name": name, "email": email},
        )
        return response.json()  # type: ignore[no-any-return]

    async def get(self, customer_id: int) -> dict[str, Any]:
        """Retrieve a customer by ID.

        Parameters
        ----------
        customer_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.get(f"/v1/customers/{customer_id}")
        return response.json()  # type: ignore[no-any-return]

    async def list(
        self, limit: int | None = None, offset: int = 0
    ) -> list[dict[str, Any]]:
        """List customers with pagination.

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
        response = await self._transport.get("/v1/customers", params=params)
        return response.json()  # type: ignore[no-any-return]


__all__ = ["CustomersClient"]
