"""
Download player reference data.

Three sources, from cheapest to most detailed:

``nba_api.stats.static.players``
    Bundled with the package. No network request. ID, names, active flag.
``nba_api.stats.endpoints.commonallplayers.CommonAllPlayers``
    One request for every player, with career span and current team.
``nba_api.stats.endpoints.commonplayerinfo.CommonPlayerInfo``
    One request *per player*, with birth date, height, weight, position,
    and draft information.

Notes
-----
The ``players`` table deliberately has no team column. A player's team at
any moment is taken from ``player_game_logs.team_id`` for that game, which
handles mid-season trades correctly.
"""

import pandas as pd


def get_static_players(active_only: bool = False) -> pd.DataFrame:
    """
    Load the player list bundled with nba_api (no network request).

    Parameters
    ----------
    active_only : bool
        If True, keep only players flagged as active.

    Returns
    -------
    pd.DataFrame
        Columns ``id``, ``full_name``, ``first_name``, ``last_name``,
        ``is_active``.

    Notes
    -----
    Intended data source: ``nba_api.stats.static.players.get_players()``
    (or ``get_active_players()``). The bundled list is a snapshot from the
    nba_api release, so very recent signings may be missing. Use it for
    quick lookups, not as the authoritative player table.

    TODO
    ----
    1. Call the static function and wrap the list of dicts in a DataFrame.
    2. Filter on ``is_active`` if requested.
    """
    raise NotImplementedError("Implement get_static_players.")


def fetch_all_players(
    season: str,
    current_season_only: bool = False,
) -> pd.DataFrame:
    """
    Retrieve every player known to the stats API as of a season.

    Parameters
    ----------
    season : str
        Season formatted as '2025-26'.
    current_season_only : bool
        If True, return only players on a roster that season
        (``is_only_current_season=1``).

    Returns
    -------
    pd.DataFrame
        Raw ``CommonAllPlayers`` rows: ``PERSON_ID``,
        ``DISPLAY_FIRST_LAST``, ``ROSTERSTATUS``, ``FROM_YEAR``,
        ``TO_YEAR``, ``TEAM_ID``, ``GAMES_PLAYED_FLAG``, ...

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source:
    ``nba_api.stats.endpoints.commonallplayers.CommonAllPlayers`` with
    ``is_only_current_season``, ``league_id``, ``season``.

    ``TEAM_ID`` here is the *current* team only. Do not use it for
    historical games.

    TODO
    ----
    1. Check offline mode.
    2. Request the endpoint through ``api_helpers.call_with_retries``.
    3. Return the ``CommonAllPlayers`` data frame.
    """
    raise NotImplementedError("Implement fetch_all_players.")


def fetch_player_info(player_id: int) -> pd.DataFrame:
    """
    Retrieve detailed biographical information for one player.

    Parameters
    ----------
    player_id : int
        NBA ``PERSON_ID``.

    Returns
    -------
    pd.DataFrame
        One raw ``CommonPlayerInfo`` row: ``PERSON_ID``, ``FIRST_NAME``,
        ``LAST_NAME``, ``BIRTHDATE``, ``HEIGHT`` (e.g. '6-8'), ``WEIGHT``,
        ``POSITION``, ``COUNTRY``, ``DRAFT_YEAR``, ``DRAFT_ROUND``,
        ``DRAFT_NUMBER``, ``FROM_YEAR``, ``TO_YEAR``, ...

    Raises
    ------
    ValueError
        If the response contains no rows for ``player_id``.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source:
    ``nba_api.stats.endpoints.commonplayerinfo.CommonPlayerInfo`` with
    ``player_id``. The endpoint also returns ``AvailableSeasons`` and
    ``PlayerHeadlineStats`` data sets; only ``CommonPlayerInfo`` is needed.

    ``DRAFT_*`` fields contain the text 'Undrafted' for undrafted players.
    The cleaning step converts that to NULL.

    TODO
    ----
    1. Check offline mode.
    2. Request one player.
    3. Return the ``CommonPlayerInfo`` frame; raise if it is empty.
    """
    raise NotImplementedError("Implement fetch_player_info.")


def fetch_player_info_batch(
    player_ids: list[int],
    skip_existing: bool = True,
) -> tuple[pd.DataFrame, list[int]]:
    """
    Retrieve biographical information for many players, one request each.

    Parameters
    ----------
    player_ids : list of int
        Players to request.
    skip_existing : bool
        If True, skip players whose raw file already exists.

    Returns
    -------
    tuple of (pd.DataFrame, list of int)
        Concatenated ``CommonPlayerInfo`` rows, and the IDs that failed.

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.

    Notes
    -----
    Count the distinct ``PLAYER_ID`` values in your game logs first. The
    batch takes at least ``n_players * config.REQUEST_DELAY_SECONDS``
    seconds, so show progress with ``tqdm``. Failures are collected, not
    raised, so one bad ID does not abort the batch.

    TODO
    ----
    1. Loop with ``tqdm``; call :func:`fetch_player_info`.
    2. Respect the request delay between calls.
    3. Save each raw response; collect failures.
    """
    raise NotImplementedError("Implement fetch_player_info_batch.")
