"""Integration tests for the API via ``ASGITransport``.

Tests each router's happy path and the domain-error-to-HTTP mapping
(``NotFoundError`` -> 404, ``ConflictError`` -> 409, ``ValidationError``
-> 422).  No network calls.
"""

import httpx
import pytest


@pytest.mark.asyncio
async def test_health_check(client: httpx.AsyncClient) -> None:
    """The health endpoint should return 200 with status 'ok'."""
    response = await client.get("/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


# -- Customer endpoints ---------------------------------------------------------


@pytest.mark.asyncio
async def test_create_customer(client: httpx.AsyncClient) -> None:
    """Creating a customer should return 201 with the customer data."""
    response = await client.post(
        "/v1/customers",
        json={"name": "Alice", "email": "alice@example.com"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data


@pytest.mark.asyncio
async def test_create_customer_duplicate_email_returns_409(
    client: httpx.AsyncClient,
) -> None:
    """Creating a customer with a duplicate email should return 409."""
    await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    response = await client.post(
        "/v1/customers", json={"name": "Bob", "email": "alice@example.com"}
    )
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_get_customer(client: httpx.AsyncClient) -> None:
    """Getting a customer by ID should return the customer."""
    created = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = created.json()["id"]

    response = await client.get(f"/v1/customers/{customer_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"


@pytest.mark.asyncio
async def test_get_customer_not_found_returns_404(client: httpx.AsyncClient) -> None:
    """Getting a non-existent customer should return 404."""
    response = await client.get("/v1/customers/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_list_customers(client: httpx.AsyncClient) -> None:
    """Listing customers should return all customers."""
    await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    await client.post("/v1/customers", json={"name": "Bob", "email": "bob@example.com"})

    response = await client.get("/v1/customers")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


# -- Pizza endpoints ------------------------------------------------------------


@pytest.mark.asyncio
async def test_create_pizza(client: httpx.AsyncClient) -> None:
    """Creating a pizza should return 201 with the pizza data."""
    response = await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Margherita"
    assert data["base_price_cents"] == 1299


@pytest.mark.asyncio
async def test_create_pizza_duplicate_returns_409(client: httpx.AsyncClient) -> None:
    """Creating a pizza with a duplicate name should return 409."""
    await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    response = await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Again", "base_price_cents": 999},
    )
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_get_pizza(client: httpx.AsyncClient) -> None:
    """Getting a pizza by ID should return the pizza."""
    created = await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    pizza_id = created.json()["id"]

    response = await client.get(f"/v1/pizzas/{pizza_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Margherita"


@pytest.mark.asyncio
async def test_get_pizza_not_found_returns_404(client: httpx.AsyncClient) -> None:
    """Getting a non-existent pizza should return 404."""
    response = await client.get("/v1/pizzas/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_list_pizzas(client: httpx.AsyncClient) -> None:
    """Listing pizzas should return all pizzas."""
    await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    await client.post(
        "/v1/pizzas",
        json={"name": "Pepperoni", "description": "Spicy", "base_price_cents": 1499},
    )

    response = await client.get("/v1/pizzas")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


# -- Order endpoints ------------------------------------------------------------


@pytest.mark.asyncio
async def test_create_order(client: httpx.AsyncClient) -> None:
    """Creating an order should return 201 with the order data."""
    # First create a customer and pizza
    cust_resp = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = cust_resp.json()["id"]
    pizza_resp = await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    pizza_id = pizza_resp.json()["id"]

    response = await client.post(
        "/v1/orders",
        json={
            "customer_id": customer_id,
            "items": [{"pizza_id": pizza_id, "quantity": 2}],
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["customer_id"] == customer_id
    assert data["total_cents"] == 2598
    assert len(data["items"]) == 1


@pytest.mark.asyncio
async def test_create_order_empty_items_returns_422(client: httpx.AsyncClient) -> None:
    """Creating an order with no items should return 422."""
    response = await client.post(
        "/v1/orders",
        json={"customer_id": 1, "items": []},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_order_not_found_returns_404(client: httpx.AsyncClient) -> None:
    """Getting a non-existent order should return 404."""
    response = await client.get("/v1/orders/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_order_status(client: httpx.AsyncClient) -> None:
    """Updating order status should return the updated order."""
    cust_resp = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = cust_resp.json()["id"]
    pizza_resp = await client.post(
        "/v1/pizzas",
        json={"name": "Margherita", "description": "Classic", "base_price_cents": 1299},
    )
    pizza_id = pizza_resp.json()["id"]

    order_resp = await client.post(
        "/v1/orders",
        json={
            "customer_id": customer_id,
            "items": [{"pizza_id": pizza_id, "quantity": 1}],
        },
    )
    order_id = order_resp.json()["id"]

    response = await client.patch(
        f"/v1/orders/{order_id}/status",
        json={"status": "preparing"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "preparing"


# -- Loyalty endpoints ----------------------------------------------------------


@pytest.mark.asyncio
async def test_create_loyalty_account(client: httpx.AsyncClient) -> None:
    """Creating a loyalty account should return 201."""
    cust_resp = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = cust_resp.json()["id"]

    response = await client.post(
        "/v1/loyalty/accounts",
        json={"customer_id": customer_id},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["customer_id"] == customer_id
    assert data["points_balance"] == 0


@pytest.mark.asyncio
async def test_create_duplicate_loyalty_account_returns_409(
    client: httpx.AsyncClient,
) -> None:
    """Creating a duplicate loyalty account should return 409."""
    cust_resp = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = cust_resp.json()["id"]

    await client.post("/v1/loyalty/accounts", json={"customer_id": customer_id})
    response = await client.post(
        "/v1/loyalty/accounts", json={"customer_id": customer_id}
    )
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_get_loyalty_account_by_customer(client: httpx.AsyncClient) -> None:
    """Getting a loyalty account by customer ID should return the account."""
    cust_resp = await client.post(
        "/v1/customers", json={"name": "Alice", "email": "alice@example.com"}
    )
    customer_id = cust_resp.json()["id"]

    await client.post("/v1/loyalty/accounts", json={"customer_id": customer_id})

    response = await client.get(f"/v1/loyalty/by-customer/{customer_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == customer_id


# -- Validation error mapping ---------------------------------------------------


@pytest.mark.asyncio
async def test_create_customer_invalid_returns_422(client: httpx.AsyncClient) -> None:
    """Creating a customer with invalid data should return 422."""
    # Missing required fields
    response = await client.post("/v1/customers", json={})
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_pizza_negative_price_returns_422(
    client: httpx.AsyncClient,
) -> None:
    """Creating a pizza with a negative price should return 422."""
    response = await client.post(
        "/v1/pizzas",
        json={"name": "Bad", "base_price_cents": -100},
    )
    assert response.status_code == 422
