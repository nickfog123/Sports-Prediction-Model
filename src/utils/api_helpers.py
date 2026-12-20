"""
Shared request discipline for every network call.

stats.nba.com has no published rate limit, blocks clients that send too
many requests, and is known to time out or refuse connections from some
cloud-hosting IP ranges. Every ``fetch_*`` function should therefore:

1. call :func:`check_offline_mode` first,
2. wrap its nba_api call in :func:`call_with_retries`,
3. pass ``timeout=config.REQUEST_TIMEOUT_SECONDS`` to the endpoint.

References
----------
* nba_api README and issues (headers, timeouts, blocking):
  https://github.com/swar/nba_api
* ``requests`` exceptions:
  https://requests.readthedocs.io/en/latest/api/#exceptions
"""

from collections.abc import Callable
from typing import Any, TypeVar

from src.config import MAX_RETRIES, OFFLINE_MODE, REQUEST_DELAY_SECONDS

T = TypeVar("T")


class OfflineModeError(RuntimeError):
    """Raised when code tries to use the network while offline mode is on."""


def check_offline_mode(offline: bool = OFFLINE_MODE) -> None:
    """
    Refuse to continue if offline mode is enabled.

    Parameters
    ----------
    offline : bool
        Current setting, default ``config.OFFLINE_MODE``. A parameter (not
        a global read) so tests can pass True.

    Returns
    -------
    None

    Raises
    ------
    OfflineModeError
        If ``offline`` is True.

    TODO
    ----
    1. Raise with a message explaining how to disable offline mode
       (``NBA_OFFLINE_MODE=false`` in ``.env``).
    """
    raise NotImplementedError("Implement check_offline_mode.")


def wait_between_requests(
    last_request_time: float | None,
    delay_seconds: float = REQUEST_DELAY_SECONDS,
) -> float:
    """
    Sleep just long enough to keep requests at least ``delay_seconds`` apart.

    Parameters
    ----------
    last_request_time : float or None
        ``time.monotonic()`` value of the previous request, or None for the
        first request.
    delay_seconds : float
        Minimum spacing between requests.

    Returns
    -------
    float
        ``time.monotonic()`` immediately after waiting; pass it back in on
        the next call.

    Notes
    -----
    Use ``time.monotonic`` rather than ``time.time``: it never jumps when
    the system clock changes.

    TODO
    ----
    1. Compute elapsed time since ``last_request_time``.
    2. Sleep the remainder if positive.
    """
    raise NotImplementedError("Implement wait_between_requests.")


def call_with_retries(
    request_fn: Callable[..., T],
    *args: Any,
    max_retries: int = MAX_RETRIES,
    base_delay_seconds: float = REQUEST_DELAY_SECONDS,
    **kwargs: Any,
) -> T:
    """
    Call a function, retrying on transient network errors with backoff.

    Parameters
    ----------
    request_fn : Callable
        Function that performs one request, e.g.
        ``leaguegamelog.LeagueGameLog``.
    *args : Any
        Positional arguments for ``request_fn``.
    max_retries : int
        Retries after the first attempt (0 = try once).
    base_delay_seconds : float
        Wait before the first retry; double it on each later retry
        (exponential backoff).
    **kwargs : Any
        Keyword arguments for ``request_fn``.

    Returns
    -------
    T
        Whatever ``request_fn`` returns.

    Raises
    ------
    Exception
        The last exception from ``request_fn`` once retries are exhausted.
    ValueError
        If ``max_retries`` is negative.

    Notes
    -----
    Retry only errors that can succeed on a second try (timeouts,
    connection errors, HTTP 429 / 5xx). A malformed parameter will fail the
    same way every time; re-raise it immediately. Log each retry.

    TODO
    ----
    1. Loop ``max_retries + 1`` times.
    2. Catch ``requests.exceptions.Timeout`` / ``ConnectionError`` (decide
       which others are transient).
    3. Sleep ``base_delay_seconds * 2 ** attempt`` between attempts.
    4. Re-raise the last exception.
    """
    raise NotImplementedError("Implement call_with_retries.")


def get_nba_api_version() -> str:
    """
    Return the installed nba_api version for ``sync_history`` records.

    Returns
    -------
    str
        For example '1.12.0', or 'unknown' if it cannot be determined.

    Notes
    -----
    Use ``importlib.metadata.version("nba_api")``; it reads package
    metadata and does not import nba_api.

    TODO
    ----
    1. Call ``importlib.metadata.version``; catch ``PackageNotFoundError``.
    """
    raise NotImplementedError("Implement get_nba_api_version.")
