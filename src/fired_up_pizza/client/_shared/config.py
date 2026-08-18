"""Client configuration.

A frozen dataclass holding base URL, API key, timeout, and retry settings
for the SDK ``Transport``.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ClientConfig:
    """Configuration for the Fired Up Pizza client SDK.

    Parameters
    ----------
    base_url : str
        Base URL of the API (e.g. ``http://localhost:8000``).
    api_key : str | None
        Optional API key sent as ``X-API-Key`` header.
    timeout : float
        Request timeout in seconds.  Defaults to 30.0.
    max_retries : int
        Maximum number of retries for retryable status codes (429, 5xx).
        Defaults to 3.
    retry_backoff : float
        Base backoff factor in seconds for exponential backoff.
        Defaults to 1.0.
    """

    base_url: str
    api_key: str | None = None
    timeout: float = 30.0
    max_retries: int = 3
    retry_backoff: float = 1.0
