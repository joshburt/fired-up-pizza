"""UI tests using Playwright/Chromium against the running stack.

These tests require the stack to be running and the API to be reachable.
They are skipped automatically when the API is not available.

These tests are synchronous on purpose. ``pytest-playwright`` supplies a
synchronous ``page`` fixture, and Playwright's sync API cannot be driven from
inside an asyncio event loop -- with ``asyncio_mode = "auto"`` an ``async def``
test here hangs indefinitely rather than failing, which is far harder to
diagnose than a normal assertion error.
"""

import socket

import httpx
import pytest
from playwright.sync_api import Page

API_URL = "http://localhost:8000"


def _api_is_reachable() -> bool:
    """Check if the API is reachable on localhost:8000.

    Returns
    -------
    bool
        ``True`` when a TCP connection to the API port succeeds.
    """
    try:
        with socket.create_connection(("localhost", 8000), timeout=2.0):
            return True
    except (TimeoutError, OSError):
        return False


skip_no_api = pytest.mark.skipif(
    not _api_is_reachable(),
    reason="API is not reachable on localhost:8000 — is the stack running?",
)


@skip_no_api
@pytest.mark.ui
def test_menu_page_renders_title(page: Page) -> None:
    """The menu page should render its title."""
    page.goto(API_URL)

    title = page.text_content("[data-testid='page-title']")

    assert title is not None
    assert "Fired Up Pizza" in title


@skip_no_api
@pytest.mark.ui
def test_menu_page_has_menu_section(page: Page) -> None:
    """The menu page should render the menu section."""
    page.goto(API_URL)

    assert page.query_selector("[data-testid='menu-section']") is not None


@skip_no_api
@pytest.mark.ui
def test_menu_reflects_api_pizza_list(page: Page) -> None:
    """The rendered menu should agree with what the API reports.

    Compared against the API rather than a fixed expected count: this tier
    runs against a persistent database whose contents vary between runs, so a
    hard-coded count would pass once and then fail.
    """
    response = httpx.get(f"{API_URL}/v1/pizzas", timeout=10.0)
    assert response.status_code == 200
    api_pizza_count = len(response.json())

    page.goto(API_URL)
    rendered_cards = page.query_selector_all("[data-testid^='pizza-card-']")

    assert len(rendered_cards) == api_pizza_count

    if api_pizza_count == 0:
        assert page.query_selector("[data-testid='no-pizzas-message']") is not None
    else:
        assert page.query_selector("[data-testid='pizza-grid']") is not None
