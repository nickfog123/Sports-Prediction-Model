"""
Season strings, game clocks, and time zones.

Conventions
-----------
* A season string is 'YYYY-YY', e.g. '2016-17', named after the calendar
  year in which it starts.
* Game dates are the official US Eastern calendar date of the game.
* Stored timestamps are UTC. Convert with :mod:`zoneinfo` using
  ``ZoneInfo("America/New_York")``; never hardcode a UTC offset, because
  daylight saving time changes it during the season.
* Elapsed game time is measured in seconds since tip-off: regulation
  periods last 720 s (12 min), overtime periods 300 s (5 min).

Notes
-----
On Windows, ``zoneinfo`` needs the ``tzdata`` package for time-zone data.
It is installed in this environment as a dependency of pandas; add it to
``requirements.txt`` explicitly if a future change removes it.

References
----------
* ``zoneinfo``: https://docs.python.org/3/library/zoneinfo.html
* ISO 8601 durations: https://en.wikipedia.org/wiki/ISO_8601#Durations
"""

from datetime import date, datetime

REGULATION_PERIODS: int = 4
REGULATION_PERIOD_SECONDS: int = 12 * 60
OVERTIME_PERIOD_SECONDS: int = 5 * 60


def season_from_start_year(start_year: int) -> str:
    """
    Format a season string from its starting calendar year.

    Parameters
    ----------
    start_year : int
        For example 2016.

    Returns
    -------
    str
        For example '2016-17'. Also handles the century boundary
        (1999 -> '1999-00').

    Raises
    ------
    ValueError
        If ``start_year`` is not a four-digit year.

    TODO
    ----
    1. Format ``f"{start_year}-{(start_year + 1) % 100:02d}"``.
    """
    raise NotImplementedError("Implement season_from_start_year.")


def season_start_year(season: str) -> int:
    """
    Extract the starting calendar year from a season string.

    Parameters
    ----------
    season : str
        For example '2016-17'.

    Returns
    -------
    int
        For example 2016.

    Raises
    ------
    ValueError
        If the season string is malformed.

    TODO
    ----
    1. Validate with ``processing.validation.validate_season_format``.
    2. Return ``int(season[:4])``.
    """
    raise NotImplementedError("Implement season_start_year.")


def season_range(start_season: str, end_season: str) -> list[str]:
    """
    List every season from ``start_season`` to ``end_season`` inclusive.

    Parameters
    ----------
    start_season : str
        For example '2016-17'.
    end_season : str
        For example '2025-26'.

    Returns
    -------
    list of str
        ``['2016-17', '2017-18', ..., '2025-26']``.

    Raises
    ------
    ValueError
        If ``start_season`` is after ``end_season``.

    TODO
    ----
    1. Convert both to start years; loop; format.
    """
    raise NotImplementedError("Implement season_range.")


def infer_current_season(today: date | None = None, rollover_month: int = 10) -> str:
    """
    Determine the NBA season in progress (or most recently started).

    Parameters
    ----------
    today : date, optional
        Reference date. None means today's US Eastern date. Passing a date
        explicitly makes the function testable.
    rollover_month : int
        First month of a new season. NBA regular seasons usually start in
        October; months before it belong to the season that started the
        previous calendar year.

    Returns
    -------
    str
        For example '2025-26' for 2026-03-01 and '2026-27' for 2026-11-01.

    Raises
    ------
    ValueError
        If ``rollover_month`` is not in 1..12.

    Notes
    -----
    Used to resolve ``config.END_SEASON = None``. In the summer (July to
    September) this returns the season that just ended, which is the right
    end season for a historical download.

    TODO
    ----
    1. Resolve ``today`` in US Eastern time if None.
    2. Choose the start year from the month.
    3. Format with :func:`season_from_start_year`.
    """
    raise NotImplementedError("Implement infer_current_season.")


def parse_iso8601_duration(value: str) -> float:
    r"""
    Convert an NBA clock / minutes string to seconds.

    Parameters
    ----------
    value : str
        ISO 8601 duration as used by the live and V3 endpoints, e.g.
        ``'PT11M45.00S'`` (11 min 45 s) or ``'PT25M01.00S'``.

    Returns
    -------
    float
        Seconds, e.g. 705.0.

    Raises
    ------
    ValueError
        If the string does not match the expected pattern.

    Notes
    -----
    The NBA uses only the ``PT..M..S`` part of the standard. A regular
    expression such as ``r"^PT(?:(\d+)M)?(?:([\d.]+)S)?$"`` covers it.
    Verify on real data whether hours (``H``) ever appear.

    TODO
    ----
    1. Match the pattern.
    2. Convert minute and second groups; missing groups count as 0.
    """
    raise NotImplementedError("Implement parse_iso8601_duration.")


def elapsed_game_seconds(period: int, seconds_remaining_in_period: float) -> float:
    """
    Convert (period, clock) to seconds elapsed since tip-off.

    Parameters
    ----------
    period : int
        1-4 for regulation, 5+ for overtime.
    seconds_remaining_in_period : float
        Seconds left on the game clock.

    Returns
    -------
    float
        Seconds since tip-off. For example period 2 with 720 s remaining
        is 720.0; period 5 with 300 s remaining is 2880.0.

    Raises
    ------
    ValueError
        If ``period`` < 1 or the remaining time exceeds the period length.

    TODO
    ----
    1. Sum the lengths of completed periods (regulation vs overtime).
    2. Add the elapsed part of the current period.
    """
    raise NotImplementedError("Implement elapsed_game_seconds.")


def utc_now_iso() -> str:
    """
    Return the current UTC time as an ISO 8601 string.

    Returns
    -------
    str
        For example '2026-01-16T01:30:00Z'.

    Notes
    -----
    Use ``datetime.now(timezone.utc)``. ``datetime.utcnow()`` returns a
    naive datetime and is deprecated.

    TODO
    ----
    1. Format with seconds precision and a trailing 'Z'.
    """
    raise NotImplementedError("Implement utc_now_iso.")


def to_eastern_date(timestamp_utc: datetime) -> date:
    """
    Convert a UTC timestamp to the US Eastern calendar date.

    Parameters
    ----------
    timestamp_utc : datetime
        Time-zone-aware UTC datetime.

    Returns
    -------
    date
        Eastern date. A game tipping off at 01:30 UTC belongs to the
        previous Eastern calendar day.

    Raises
    ------
    ValueError
        If ``timestamp_utc`` is naive (has no ``tzinfo``).

    TODO
    ----
    1. Check ``tzinfo``.
    2. ``astimezone(ZoneInfo("America/New_York")).date()``.
    """
    raise NotImplementedError("Implement to_eastern_date.")
