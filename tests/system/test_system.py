"""System tests against the container stack and real PostgreSQL.

These tests require Docker and the ``compose.yaml`` stack to be running.
They are skipped automatically when PostgreSQL is not reachable.
"""

import socket
from typing import Any
from uuid import uuid4

import httpx
import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

POSTGRES_URL = "postgresql+asyncpg://fup:fup@localhost:5432/fup"
API_URL = "http://localhost:8000"


def _pg_is_reachable() -> bool:
    """Check if PostgreSQL is reachable on localhost:5432.

    Returns
    -------
    bool
    """
    try:
        with socket.create_connection(("localhost", 5432), timeout=2.0):
            return True
    except (TimeoutError, OSError):
        return False


def _api_is_reachable() -> bool:
    """Check if the API is reachable on localhost:8000.

    Returns
    -------
    bool
    """
    try:
        with socket.create_connection(("localhost", 8000), timeout=2.0):
            return True
    except (TimeoutError, OSError):
        return False


skip_no_postgres = pytest.mark.skipif(
    not _pg_is_reachable(),
    reason="PostgreSQL is not reachable on localhost:5432 — is the container stack running?",
)

skip_no_api = pytest.mark.skipif(
    not _api_is_reachable(),
    reason="API is not reachable on localhost:8000 — is the container stack running?",
)


@skip_no_postgres
@skip_no_api
@pytest.mark.asyncio
@pytest.mark.system
async def test_health_endpoint() -> None:
    """The health endpoint should return 200 with status 'ok'."""
    async with httpx.AsyncClient(base_url=API_URL, timeout=10.0) as client:
        response = await client.get("/v1/health")
        assert response.status_code == 200
        data: dict[str, Any] = response.json()
        assert data["status"] == "ok"


@skip_no_postgres
@skip_no_api
@pytest.mark.asyncio
@pytest.mark.system
async def test_create_then_read_round_trip() -> None:
    """A full create-then-read round trip should work against PostgreSQL."""
    # Unique per run: this tier runs against a persistent database, so fixed
    # values would collide with a previous run's rows on unique constraints.
    unique = uuid4().hex[:12]

    async with httpx.AsyncClient(base_url=API_URL, timeout=10.0) as client:
        cust_resp = await client.post(
            "/v1/customers",
            json={"name": "System Test User", "email": f"system-{unique}@test.com"},
        )
        assert cust_resp.status_code == 201
        customer_id: int = cust_resp.json()["id"]

        get_resp = await client.get(f"/v1/customers/{customer_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["name"] == "System Test User"

        pizza_resp = await client.post(
            "/v1/pizzas",
            json={
                "name": f"Test Pizza {unique}",
                "description": "System test",
                "base_price_cents": 1500,
            },
        )
        assert pizza_resp.status_code == 201
        pizza_id: int = pizza_resp.json()["id"]

        order_resp = await client.post(
            "/v1/orders",
            json={
                "customer_id": customer_id,
                "items": [{"pizza_id": pizza_id, "quantity": 1}],
            },
        )
        assert order_resp.status_code == 201
        assert order_resp.json()["total_cents"] == 1500


@skip_no_postgres
@pytest.mark.asyncio
@pytest.mark.system
async def test_migrations_applied() -> None:
    """Migrations should have been applied against PostgreSQL."""
    engine = create_async_engine(POSTGRES_URL, echo=False)
    async with engine.begin() as conn:
        result = await conn.execute(
            text(
                "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public'"
            )
        )
        count: int = result.scalar_one()
        assert count >= 6, f"Expected at least 6 tables, found {count}"
    await engine.dispose()
