"""Domain exception hierarchy.

All domain errors inherit from ``AppError`` so that callers can catch the
base type when they do not care about the specific failure.  The hierarchy
maps directly to HTTP status codes in ``api/exception_handlers.py``.
"""


class AppError(Exception):
    """Base exception for all application-level domain errors.

    Maps to HTTP 500 (Internal Server Error) by default.
    """


class NotFoundError(AppError):
    """Raised when a requested entity does not exist.

    Maps to HTTP 404.
    """


class ConflictError(AppError):
    """Raised when an operation would violate a uniqueness constraint.

    Maps to HTTP 409.
    """


class ValidationError(AppError):
    """Raised when input data fails domain validation.

    Maps to HTTP 422.
    """
