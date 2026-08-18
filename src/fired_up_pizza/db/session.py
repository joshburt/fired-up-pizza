"""Async database engine, session factory, and request-scoped session dependency.

Engine creation works for both ``sqlite+aiosqlite`` and ``postgresql+asyncpg``
from a single URL with **no dialect branching** in application code.
"""

from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from fired_up_pizza.settings import Settings


def create_engine(database_url: str):  # type: ignore[no-untyped-def]
    """Build an async SQLAlchemy engine from a database URL."""
    return create_async_engine(database_url, echo=False)


def create_session_factory(engine):  # type: ignore[no-untyped-def]
    """Build a configured ``async_sessionmaker``."""
    return async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )


async def get_session() -> AsyncIterator[AsyncSession]:
    """FastAPI dependency that yields a request-scoped session.

    Commits on success, rolls back on exception, and always closes the
    session.
    """
    settings = Settings()
    engine = create_engine(settings.database_url)
    session_factory = create_session_factory(engine)  # type: ignore[no-untyped-call]
    session = session_factory()
    try:
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()
        await engine.dispose()
