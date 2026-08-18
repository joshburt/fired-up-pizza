"""HTTP transport layer for the client SDK.

Owns the ``httpx.AsyncClient``, base URL, auth header, timeout, and retry
behaviour.  Maps HTTP status codes to the SDK error hierarchy so callers
never touch raw status codes.
"""

from __future__ import annotations

import asyncio
from typing import Any

import httpx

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

STATUS_CODE_MAP: dict[int, type[ApiError]] = {
    401: AuthenticationError,
    404: NotFoundError,
    409: ConflictError,
    422: ValidationError,
    429: RateLimitError,
}

RETRYABLE_STATUSES: set[int] = {429, 502, 503, 504}


class Transport:
    """HTTP transport wrapping an ``httpx.AsyncClient``.

    Handles base URL resolution, authentication, timeouts, retries with
    exponential backoff, and error mapping.

    Parameters
    ----------
    config : ClientConfig
    """

    def __init__(self, config: ClientConfig) -> None:
        self._config = config
        headers: dict[str, str] = {}
        if config.api_key is not None:
            headers["X-API-Key"] = config.api_key
        self._client = httpx.AsyncClient(
            base_url=config.base_url,
            timeout=config.timeout,
            headers=headers,
        )

    async def request(
        self,
        method: str,
        path: str,
        **kwargs: Any,
    ) -> httpx.Response:
        """Perform an HTTP request with retry and error mapping.

        Parameters
        ----------
        method : str
            HTTP method (``GET``, ``POST``, ``PATCH``, etc.).
        path : str
            Request path (e.g. ``/v1/pizzas``).  Relative paths are resolved
            against the configured base URL.
        **kwargs : Any
            Additional arguments forwarded to ``httpx.AsyncClient.request``.

        Returns
        -------
        httpx.Response

        Raises
        ------
        ApiError
            Subclass of ``ApiError`` corresponding to the HTTP status code.
        """
        last_error: ApiError | None = None

        for attempt in range(self._config.max_retries + 1):
            if attempt > 0:
                backoff = self._config.retry_backoff * (2 ** (attempt - 1))
                await asyncio.sleep(backoff)

            try:
                response = await self._client.request(method, path, **kwargs)
            except httpx.TimeoutException as exc:
                if attempt < self._config.max_retries:
                    continue
                raise ApiError(
                    message=f"Request timed out after {self._config.timeout}s",
                    status_code=0,
                    body=str(exc),
                ) from exc
            except httpx.HTTPError as exc:
                if attempt < self._config.max_retries:
                    continue
                raise ApiError(
                    message="Request failed after retries",
                    status_code=0,
                    body=str(exc),
                ) from exc

            if (
                response.status_code in RETRYABLE_STATUSES
                and attempt < self._config.max_retries
            ):
                last_error = _build_error(response)
                continue

            _raise_for_status(response)
            return response

        # All retries exhausted. Deliberately not an ``assert``: assertions are
        # stripped under ``python -O``, and this is control flow that must hold.
        if last_error is None:
            raise RuntimeError("retry loop exited without recording an error")
        raise last_error

    async def get(self, path: str, **kwargs: Any) -> httpx.Response:
        """Perform a GET request."""
        return await self.request("GET", path, **kwargs)

    async def post(self, path: str, **kwargs: Any) -> httpx.Response:
        """Perform a POST request."""
        return await self.request("POST", path, **kwargs)

    async def patch(self, path: str, **kwargs: Any) -> httpx.Response:
        """Perform a PATCH request."""
        return await self.request("PATCH", path, **kwargs)

    async def delete(self, path: str, **kwargs: Any) -> httpx.Response:
        """Perform a DELETE request."""
        return await self.request("DELETE", path, **kwargs)

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        await self._client.aclose()


def _build_error(response: httpx.Response) -> ApiError:
    """Build an ``ApiError`` from an HTTP response.

    Parameters
    ----------
    response : httpx.Response

    Returns
    -------
    ApiError
    """
    status = response.status_code
    error_cls = STATUS_CODE_MAP.get(status, ServerError)
    try:
        body = response.text
    except Exception:
        body = None
    return error_cls(
        message=f"HTTP {status}: {response.reason_phrase}",
        status_code=status,
        body=body,
    )


def _raise_for_status(response: httpx.Response) -> None:
    """Raise an SDK error for non-2xx responses.

    Parameters
    ----------
    response : httpx.Response

    Raises
    ------
    ApiError
    """
    if response.is_success:
        return
    raise _build_error(response)
