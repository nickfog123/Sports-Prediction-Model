"""
Read and write files under ``data/`` and ``results/``.

All file I/O goes through these helpers so that formats, encodings, and
overwrite rules are consistent everywhere.

References
----------
* ``DataFrame.to_parquet``:
  https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_parquet.html
* Apache Parquet / pyarrow: https://arrow.apache.org/docs/python/parquet.html
"""

from collections.abc import Iterable
from pathlib import Path
from typing import Any

import pandas as pd

from src.config import PROJECT_DIRECTORIES


def ensure_directories(paths: Iterable[Path] = PROJECT_DIRECTORIES) -> list[Path]:
    """
    Create the project's data and output folders if they are missing.

    Parameters
    ----------
    paths : Iterable of Path
        Folders to create. Defaults to ``config.PROJECT_DIRECTORIES``.

    Returns
    -------
    list of Path
        The folders that were newly created.

    Raises
    ------
    NotADirectoryError
        If a path exists but is a file.

    TODO
    ----
    1. For each path, ``mkdir(parents=True, exist_ok=True)``.
    2. Track which ones did not exist before.
    """
    raise NotImplementedError("Implement ensure_directories.")


def slugify(text: str) -> str:
    r"""
    Make a string safe and predictable for use in file names.

    Parameters
    ----------
    text : str
        For example 'Regular Season'.

    Returns
    -------
    str
        Lowercase with spaces replaced by underscores and characters that
        Windows forbids in file names (``<>:"/\|?*``) removed, e.g.
        ``'regular_season'``.

    TODO
    ----
    1. Lowercase, strip, replace whitespace, drop forbidden characters.
    """
    raise NotImplementedError("Implement slugify.")


def save_dataframe(df: pd.DataFrame, path: Path, overwrite: bool = False) -> Path:
    """
    Write a DataFrame to Parquet or CSV based on the file extension.

    Parameters
    ----------
    df : pd.DataFrame
        Data to write.
    path : Path
        Destination ending in ``.parquet`` or ``.csv``.
    overwrite : bool
        If False and ``path`` exists, raise instead of replacing it.

    Returns
    -------
    Path
        ``path``.

    Raises
    ------
    FileExistsError
        If the file exists and ``overwrite`` is False.
    ValueError
        If the extension is not supported.

    Notes
    -----
    Write to a temporary file in the same folder and rename it into place,
    so an interrupted write never leaves a truncated file that looks valid.

    Parquet stores dtypes, so ``game_id`` stays a string. CSV does not:
    pass ``dtype={"GAME_ID": str}`` when reading CSV back.

    TODO
    ----
    1. Check extension and overwrite rule.
    2. Create the parent folder.
    3. Write to ``path.with_suffix(path.suffix + ".tmp")`` then
       ``Path.replace``.
    """
    raise NotImplementedError("Implement save_dataframe.")


def load_dataframe(path: Path) -> pd.DataFrame:
    """
    Read a DataFrame written by :func:`save_dataframe`.

    Parameters
    ----------
    path : Path
        A ``.parquet`` or ``.csv`` file.

    Returns
    -------
    pd.DataFrame
        The stored data.

    Raises
    ------
    FileNotFoundError
        If ``path`` does not exist.
    ValueError
        If the extension is not supported.

    TODO
    ----
    1. Dispatch on extension; keep ID columns as strings for CSV.
    """
    raise NotImplementedError("Implement load_dataframe.")


def save_json(payload: dict[str, Any], path: Path, overwrite: bool = False) -> Path:
    """
    Write a JSON-serializable dictionary to disk (used for live payloads).

    Parameters
    ----------
    payload : dict
        Data to write.
    path : Path
        Destination ending in ``.json``.
    overwrite : bool
        If False and ``path`` exists, raise.

    Returns
    -------
    Path
        ``path``.

    Raises
    ------
    FileExistsError
        If the file exists and ``overwrite`` is False.
    TypeError
        If ``payload`` is not JSON-serializable.

    TODO
    ----
    1. ``json.dump`` with ``encoding="utf-8"`` via a temporary file.
    """
    raise NotImplementedError("Implement save_json.")


def load_json(path: Path) -> dict[str, Any]:
    """
    Read a JSON file written by :func:`save_json`.

    Parameters
    ----------
    path : Path
        A ``.json`` file.

    Returns
    -------
    dict
        Parsed content.

    Raises
    ------
    FileNotFoundError
        If ``path`` does not exist.
    json.JSONDecodeError
        If the file is not valid JSON.

    TODO
    ----
    1. Open with UTF-8 and ``json.load``.
    """
    raise NotImplementedError("Implement load_json.")
