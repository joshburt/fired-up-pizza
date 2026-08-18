"""Alembic async migration environment.

Uses ``async`` engine and ``run_async`` to apply migrations.  Metadata is
loaded from the model registry so autogenerate sees the full schema.
"""

import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import create_async_engine

# Import all models so Alembic autogenerate can detect them
from fired_up_pizza.db.models.customer import Customer  # noqa: F401
from fired_up_pizza.db.models.loyalty import (  # noqa: F401
    LoyaltyAccount,
    LoyaltyTransaction,
)
from fired_up_pizza.db.models.order import Order, OrderItem  # noqa: F401
from fired_up_pizza.db.models.pizza import Pizza  # noqa: F401
from fired_up_pizza.db.registry import Base
from fired_up_pizza.settings import Settings

# Alembic Config object
config = context.config

# Set up Python logging from the alembic.ini [loggers] section
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata for autogenerate support
target_metadata = Base.metadata


def _resolve_url() -> str:
    """Resolve the database URL to migrate.

    ``Settings`` is authoritative so that ``APP_DATABASE_URL`` selects the
    target the same way it does for the running application. Without this the
    migration chain could only ever reach the SQLite default hard-coded in
    ``alembic.ini``, making PostgreSQL unreachable.

    Returns
    -------
    str
        The resolved SQLAlchemy database URL.

    Raises
    ------
    RuntimeError
        If neither the settings nor ``alembic.ini`` supply a URL.
    """
    url = Settings().database_url or config.get_main_option("sqlalchemy.url")
    if not url:
        raise RuntimeError(
            "No database URL: set APP_DATABASE_URL or sqlalchemy.url in alembic.ini"
        )
    return url


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode (emit SQL without connecting)."""
    url = _resolve_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """Configure and run migrations on a connection."""
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Create an async engine and run migrations."""
    engine = create_async_engine(_resolve_url(), poolclass=pool.NullPool)

    async with engine.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await engine.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode (connect to database)."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
