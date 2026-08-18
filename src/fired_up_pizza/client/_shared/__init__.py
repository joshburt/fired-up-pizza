"""Shared client SDK internals — transport, config, and error hierarchy."""

from fired_up_pizza.client._shared.config import ClientConfig
from fired_up_pizza.client._shared.errors import (
    ApiError,
    AuthenticationError,
    ConflictError,
    NotFoundError,
    RateLimitError,
    ServerError,
    ValidationError,
)
from fired_up_pizza.client._shared.transport import Transport

__all__ = [
    "ApiError",
    "AuthenticationError",
    "ClientConfig",
    "ConflictError",
    "NotFoundError",
    "RateLimitError",
    "ServerError",
    "Transport",
    "ValidationError",
]
