"""Application configuration via pydantic-settings.

Uses a single ``Settings`` model loaded from environment variables and
``.env`` file.  Every setting is prefixed with ``APP_``.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application-level configuration.

    Precedence (highest first): explicit constructor arguments,
    ``APP_*`` environment variables, ``.env`` file, field defaults.
    """

    model_config = SettingsConfigDict(
        env_prefix="APP_",
        env_file=".env",
        extra="ignore",
        frozen=True,
    )

    database_url: str = "sqlite+aiosqlite:///./data/app.db"
    """SQLAlchemy async database URL.

    Development: ``sqlite+aiosqlite:///./data/app.db``
    Tests:       ``sqlite+aiosqlite://`` (in-memory)
    Production:  ``postgresql+asyncpg://user:pass@host/db``
    """

    debug: bool = False
    """Enable debug-level logging and FastAPI debug mode."""

    log_level: str = "info"
    """Logging level: ``debug``, ``info``, ``warning``, ``error``."""

    secret_key: str = "change-me-in-production"
    """Secret key for session signing / security (replace in production)."""
