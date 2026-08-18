"""FastAPI application factory.

Two entry points:

* ``create_app(...)`` — accepts optional service overrides for test injection.
* ``create_app_from_settings(settings=None)`` — production entry point for
  uvicorn.

There is **no** module-level ``app = FastAPI(...)``.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader
from sqlalchemy import text

from fired_up_pizza.api.exception_handlers import register_exception_handlers
from fired_up_pizza.api.providers import (
    get_customer_service,
    get_loyalty_service,
    get_order_service,
    get_pizza_service,
)
from fired_up_pizza.api.routers import customers, health, loyalty, orders, pizzas
from fired_up_pizza.api.schemas.health import HealthRead
from fired_up_pizza.db.repositories.pizza import PizzaRepository
from fired_up_pizza.db.session import create_engine, create_session_factory
from fired_up_pizza.services.customer_service import CustomerService
from fired_up_pizza.services.loyalty_service import LoyaltyService
from fired_up_pizza.services.order_service import OrderService
from fired_up_pizza.services.pizza_service import PizzaService
from fired_up_pizza.settings import Settings

HERE = Path(__file__).resolve().parent


def _setup_jinja(app: FastAPI) -> None:
    """Configure Jinja2 templates and attach them to the app state."""
    template_dir = HERE / "templates"
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=True,
    )
    app.state.jinja_env = env


def _render_template(app: FastAPI, name: str, **context: object) -> str:
    """Render a Jinja2 template using the app's configured environment."""
    template = app.state.jinja_env.get_template(name)
    return str(template.render(**context))


def create_app(
    customer_service: CustomerService | None = None,
    pizza_service: PizzaService | None = None,
    order_service: OrderService | None = None,
    loyalty_service: LoyaltyService | None = None,
) -> FastAPI:
    """Build the FastAPI application with optional service overrides.

    Parameters
    ----------
    customer_service : CustomerService | None
        Optional override for test injection.
    pizza_service : PizzaService | None
        Optional override for test injection.
    order_service : OrderService | None
        Optional override for test injection.
    loyalty_service : LoyaltyService | None
        Optional override for test injection.

    Returns
    -------
    FastAPI
    """

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        """Application lifespan — configure startup / shutdown."""
        _setup_jinja(_app)
        yield

    app = FastAPI(
        title="Fired Up Pizza",
        lifespan=lifespan,
    )

    register_exception_handlers(app)

    static_dir = HERE / "static"
    if static_dir.is_dir():
        app.mount(
            "/static",
            StaticFiles(directory=str(static_dir)),
            name="static",
        )

    # Override providers if service instances were injected
    if pizza_service is not None:
        app.dependency_overrides[get_pizza_service] = lambda s=pizza_service: s
    if customer_service is not None:
        app.dependency_overrides[get_customer_service] = lambda s=customer_service: s
    if order_service is not None:
        app.dependency_overrides[get_order_service] = lambda s=order_service: s
    if loyalty_service is not None:
        app.dependency_overrides[get_loyalty_service] = lambda s=loyalty_service: s

    # API routes
    app.include_router(health.router, prefix="/v1")
    app.include_router(customers.router, prefix="/v1")
    app.include_router(pizzas.router, prefix="/v1")
    app.include_router(orders.router, prefix="/v1")
    app.include_router(loyalty.router, prefix="/v1")

    _setup_jinja(app)

    @app.get("/", response_class=HTMLResponse)
    async def menu_page(request: Request) -> HTMLResponse:
        """Render the menu page listing all pizzas."""
        svc = pizza_service
        if svc is None:
            svc = app.dependency_overrides.get(get_pizza_service, lambda: None)()
        if svc is None:
            pizzas_list: list = []  # type: ignore[type-arg]
        else:
            pizzas_list = await svc.list_pizzas()
        html = _render_template(
            app,
            "menu.html",
            request=request,
            pizzas=pizzas_list,
        )
        return HTMLResponse(content=html)

    @app.get("/v1/health", response_model=HealthRead)
    async def health_check() -> HealthRead:
        """Return a JSON health status."""
        return HealthRead(status="ok")

    return app


def create_app_from_settings(settings: Settings | None = None) -> FastAPI:
    """Production wiring — builds from settings and returns an app.

    This is the **uvicorn entry point**.

    Parameters
    ----------
    settings : Settings | None
        If ``None``, defaults are loaded from the environment.

    Returns
    -------
    FastAPI
    """
    if settings is None:
        settings = Settings()

    engine = create_engine(settings.database_url)
    session_factory = create_session_factory(engine)  # type: ignore[no-untyped-call]

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        """Application lifespan — verify DB, then clean up."""
        _setup_jinja(_app)
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        yield
        await engine.dispose()

    app = FastAPI(
        title="Fired Up Pizza",
        lifespan=lifespan,
    )

    register_exception_handlers(app)

    static_dir = HERE / "static"
    if static_dir.is_dir():
        app.mount(
            "/static",
            StaticFiles(directory=str(static_dir)),
            name="static",
        )

    app.include_router(health.router, prefix="/v1")
    app.include_router(customers.router, prefix="/v1")
    app.include_router(pizzas.router, prefix="/v1")
    app.include_router(orders.router, prefix="/v1")
    app.include_router(loyalty.router, prefix="/v1")

    _setup_jinja(app)

    @app.get("/", response_class=HTMLResponse)
    async def menu_page(request: Request) -> HTMLResponse:
        """Render the menu page listing all pizzas."""
        async with session_factory() as session:
            repo = PizzaRepository(session)
            pizzas_list = list(await repo.list())
            html = _render_template(
                app,
                "menu.html",
                request=request,
                pizzas=pizzas_list,
            )
            return HTMLResponse(content=html)

    @app.get("/v1/health", response_model=HealthRead)
    async def health_check() -> HealthRead:
        """Return a JSON health status."""
        return HealthRead(status="ok")

    return app
