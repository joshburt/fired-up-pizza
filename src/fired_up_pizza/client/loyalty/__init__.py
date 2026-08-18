"""Loyalty sub-client."""

from __future__ import annotations

from typing import Any

from fired_up_pizza.client._shared.transport import Transport


class LoyaltyClient:
    """Sub-client for loyalty account API operations.

    Parameters
    ----------
    transport : Transport
    """

    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    async def create_account(self, customer_id: int) -> dict[str, Any]:
        """Create a new loyalty account for a customer.

        Parameters
        ----------
        customer_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.post(
            "/v1/loyalty/accounts",
            json={"customer_id": customer_id},
        )
        return response.json()  # type: ignore[no-any-return]

    async def get_account(self, account_id: int) -> dict[str, Any]:
        """Retrieve a loyalty account by ID.

        Parameters
        ----------
        account_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.get(f"/v1/loyalty/accounts/{account_id}")
        return response.json()  # type: ignore[no-any-return]

    async def get_by_customer(self, customer_id: int) -> dict[str, Any]:
        """Retrieve a loyalty account by customer ID.

        Parameters
        ----------
        customer_id : int

        Returns
        -------
        dict[str, Any]
        """
        response = await self._transport.get(f"/v1/loyalty/by-customer/{customer_id}")
        return response.json()  # type: ignore[no-any-return]


__all__ = ["LoyaltyClient"]
