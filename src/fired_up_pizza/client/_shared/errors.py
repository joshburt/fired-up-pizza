"""Client SDK error hierarchy.

All SDK errors inherit from ``ApiError`` so that callers can catch the
base type when they do not care about the specific failure.  HTTP status
codes are mapped to these errors in ``Transport._raise_for_status`` so
SDK callers never handle raw status codes.
"""


class ApiError(Exception):
    """Base exception for all client SDK errors.

    Parameters
    ----------
    message : str
        Human-readable description of the error.
    status_code : int
        The HTTP status code that triggered this error.
    body : str | None
        Optional response body text.
    """

    def __init__(self, message: str, status_code: int, body: str | None = None) -> None:
        self.status_code = status_code
        self.body = body
        super().__init__(message)


class AuthenticationError(ApiError):
    """Raised when the API returns a 401 Unauthorized response."""


class NotFoundError(ApiError):
    """Raised when the API returns a 404 Not Found response."""


class ConflictError(ApiError):
    """Raised when the API returns a 409 Conflict response."""


class ValidationError(ApiError):
    """Raised when the API returns a 422 Unprocessable Entity response."""


class RateLimitError(ApiError):
    """Raised when the API returns a 429 Too Many Requests response."""


class ServerError(ApiError):
    """Raised when the API returns a 5xx Server Error response."""
