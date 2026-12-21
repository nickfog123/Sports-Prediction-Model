"""
Read the raw game-log JSON files into clean pandas DataFrames.

This module is the single entry point between the files that
``current_box_score.py`` / ``update_current_season.py`` write and everything
downstream (exploration, features, models). It only *reads* local files: no
network requests, no writes, no changes to the JSON on disk.

Raw file layout (as produced by current_box_score.py)
-----------------------------------------------------
``data/raw/game_logs/<season>.txt`` is JSON::

    {
      "1630173": {                       # player_id, a STRING after JSON round-trip
        "name": "Precious Achiuwa",
        "box_scores": [
          {"Player_ID": 1630173, "Game_ID": "0022001069",
           "GAME_DATE": "May 16, 2021", "MATCHUP": "MIA @ DET", "WL": "W",
           "MIN": 42, "PTS": 23, "REB": 10, ...},
          ...                            # one dict per game
        ]
      },
      ...
    }

Two known quirks this module is responsible for fixing, because every
downstream consumer would otherwise get them wrong:

1. ``GAME_DATE`` arrives as text like ``"May 16, 2021"``. As a string it
   sorts alphabetically (December before February), so it must be parsed to
   a real datetime before any "last N games" logic.
2. The NBA endpoint returns a player's games newest-first. Models that think
   in chronological order need them sorted oldest-first.

Both are handled here so no one downstream has to remember them.
"""

import json
from pathlib import Path

import pandas as pd

#: Folder holding the raw season files. Matches current_box_score.py.
#: parents[2] is the project root: src/ingestion/this_file -> project root.
GAME_LOGS_DIR: Path = Path(__file__).resolve().parents[2] / "data" / "raw" / "game_logs"

#: Columns stored as text, so pandas does not turn them into numbers and
#: strip leading zeros (Game_ID) or misparse them.
_TEXT_COLUMNS: tuple[str, ...] = ("Game_ID", "MATCHUP", "WL")


def season_file_path(season: str, game_logs_dir: Path = GAME_LOGS_DIR) -> Path:
    """
    Build the path to one season's raw JSON file.

    Parameters
    ----------
    season : str
        Season string exactly as used when downloading, e.g. '2020-21'.
    game_logs_dir : Path
        Folder containing the season files. Defaults to ``GAME_LOGS_DIR``.

    Returns
    -------
    Path
        For example ``data/raw/game_logs/2020-21.txt``.

    TODO
    ----
    1. Join ``game_logs_dir`` with ``f"{season}.txt"`` and return it.
    """
    raise NotImplementedError("Implement season_file_path.")


def load_season_raw(season: str, game_logs_dir: Path = GAME_LOGS_DIR) -> dict:
    """
    Load one season file as the raw nested dictionary, unchanged.

    Use this when you want the original ``{player_id: {name, box_scores}}``
    structure. For analysis, prefer :func:`load_season_dataframe`.

    Parameters
    ----------
    season : str
        Season string, e.g. '2020-21'.
    game_logs_dir : Path
        Folder containing the season files.

    Returns
    -------
    dict
        Keys are player-ID strings; values are ``{"name": str,
        "box_scores": list[dict]}``.

    Raises
    ------
    FileNotFoundError
        If the season has not been downloaded.
    json.JSONDecodeError
        If the file is not valid JSON (e.g. a corrupted/empty file).

    TODO
    ----
    1. Build the path with :func:`season_file_path`.
    2. Raise FileNotFoundError with a helpful message if it does not exist.
    3. Open it (encoding='utf-8') and return ``json.load(...)``.
    """
    raise NotImplementedError("Implement load_season_raw.")


def load_season_dataframe(season: str, game_logs_dir: Path = GAME_LOGS_DIR) -> pd.DataFrame:
    """
    Load one season as a flat, cleaned, chronologically sorted DataFrame.

    One row per player-game, every box-score column, plus the player's name.
    This is the main function most code should call.

    Parameters
    ----------
    season : str
        Season string, e.g. '2020-21'.
    game_logs_dir : Path
        Folder containing the season files.

    Returns
    -------
    pd.DataFrame
        One row per player-game. ``GAME_DATE`` is a real datetime, rows are
        sorted by ``Player_ID`` then ``GAME_DATE`` ascending (oldest first),
        and a ``season`` column is added. ``Game_ID`` stays a string.

    Raises
    ------
    FileNotFoundError
        If the season has not been downloaded.
    ValueError
        If the loaded data has no games (empty file / failed download).

    Notes
    -----
    Suggested steps, in order:

    * ``raw = load_season_raw(season, game_logs_dir)``
    * Flatten: ``rows = [g for p in raw.values() for g in p["box_scores"]]``
      (the per-game dicts already carry ``Player_ID``).
    * Add the player name: either merge it from ``raw`` or add it while
      flattening (``{**g, "player_name": p["name"]}``).
    * ``df = pd.DataFrame(rows)``.
    * Add ``df["season"] = season``.
    * Parse dates: ``df["GAME_DATE"] = pd.to_datetime(df["GAME_DATE"])``.
    * Keep IDs as strings: ``df["Game_ID"] = df["Game_ID"].astype("string")``.
    * Sort: ``df.sort_values(["Player_ID", "GAME_DATE"]).reset_index(drop=True)``.

    TODO
    ----
    1. Load the raw dict.
    2. Flatten to one list of per-game dicts (attach the player name).
    3. Build the DataFrame; raise ValueError if it is empty.
    4. Add the ``season`` column.
    5. Parse ``GAME_DATE`` to datetime; keep ``_TEXT_COLUMNS`` as text.
    6. Sort by player then date ascending; reset the index.
    """
    raise NotImplementedError("Implement load_season_dataframe.")


def load_seasons_dataframe(
    seasons: list[str],
    game_logs_dir: Path = GAME_LOGS_DIR,
) -> pd.DataFrame:
    """
    Load several seasons and stack them into one DataFrame.

    Parameters
    ----------
    seasons : list of str
        Season strings, e.g. ``["2020-21", "2021-22"]``.
    game_logs_dir : Path
        Folder containing the season files.

    Returns
    -------
    pd.DataFrame
        All requested seasons concatenated, sorted by ``Player_ID`` then
        ``GAME_DATE`` ascending. The ``season`` column distinguishes them.

    Raises
    ------
    FileNotFoundError
        If any requested season has not been downloaded.

    Notes
    -----
    Decide how to treat a season that fails to load: skip it with a warning,
    or fail the whole call. Document whichever you choose.

    TODO
    ----
    1. Call :func:`load_season_dataframe` for each season.
    2. ``pd.concat(frames, ignore_index=True)``.
    3. Sort by ``Player_ID`` then ``GAME_DATE``; reset the index.
    """
    raise NotImplementedError("Implement load_seasons_dataframe.")


def get_player_games(
    df: pd.DataFrame,
    player_id: int | str,
    last_n: int | None = None,
    before_date: str | pd.Timestamp | None = None,
) -> pd.DataFrame:
    """
    Return one player's games from an already-loaded DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Output of :func:`load_season_dataframe` or
        :func:`load_seasons_dataframe`.
    player_id : int or str
        NBA player ID. ``Player_ID`` inside the games is an integer, so
        compare against ``int(player_id)`` to accept either type.
    last_n : int, optional
        If given, return only the most recent ``last_n`` games (the last
        rows after the ascending sort).
    before_date : str or pd.Timestamp, optional
        If given, keep only games strictly before this date. Use this when
        building model inputs so a prediction never sees the game it is
        predicting or anything later (no look-ahead leakage).

    Returns
    -------
    pd.DataFrame
        The player's games, still sorted oldest-first.

    Raises
    ------
    KeyError
        If the player ID is not present in ``df``.

    Notes
    -----
    Apply ``before_date`` *before* ``last_n``, so "last 10 games before this
    date" means the 10 games immediately preceding the cutoff, not the 10
    most recent overall.

    TODO
    ----
    1. Filter ``df`` to ``df["Player_ID"] == int(player_id)``; raise KeyError
       if empty.
    2. If ``before_date`` is set, keep rows with ``GAME_DATE < before_date``
       (strict ``<``). Convert a string cutoff with ``pd.to_datetime``.
    3. If ``last_n`` is set, take the last ``last_n`` rows (``.tail(last_n)``).
    4. Return the result.
    """
    raise NotImplementedError("Implement get_player_games.")


def available_seasons(game_logs_dir: Path = GAME_LOGS_DIR) -> list[str]:
    """
    List the seasons that have a downloaded file, without loading them.

    Parameters
    ----------
    game_logs_dir : Path
        Folder containing the season files.

    Returns
    -------
    list of str
        Season strings (e.g. ``["2020-21", "2021-22"]``), sorted, excluding
        the ``*_failed.txt`` files.

    TODO
    ----
    1. Glob ``game_logs_dir`` for ``*.txt``.
    2. Drop any whose stem ends with ``_failed``.
    3. Return the sorted stems.
    """
    raise NotImplementedError("Implement available_seasons.")
