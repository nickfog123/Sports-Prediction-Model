"""
Project-wide logging setup.

Use one logger per module::

    from src.utils.logger import get_logger

    logger = get_logger(__name__)
    logger.info("Downloaded %d rows for %s", n_rows, season)

Notes
-----
This module is implemented (it is infrastructure, not project logic).
Calling :func:`get_logger` without ``log_file`` writes to the console only.
Pass ``log_file=config.LOG_FILE`` from scripts to also write to ``logs/``.
Importing the module has no side effects.
"""

import logging
from pathlib import Path

from src.config import LOG_FORMAT, LOG_LEVEL

_ROOT_LOGGER_NAME = "nba_live_prob"


def get_logger(
    name: str,
    level: str = LOG_LEVEL,
    log_file: Path | None = None,
) -> logging.Logger:
    """
    Return a configured logger in the ``nba_live_prob`` hierarchy.

    Parameters
    ----------
    name : str
        Usually ``__name__`` of the calling module.
    level : str
        Logging level name, default ``config.LOG_LEVEL``.
    log_file : Path, optional
        If given, also append log records to this file. The parent folder
        is created if needed.

    Returns
    -------
    logging.Logger
        Logger named ``nba_live_prob.<name>``. Handlers are attached once
        to the shared root logger, so repeated calls do not duplicate
        output.

    Raises
    ------
    ValueError
        If ``level`` is not a valid logging level name.
    """
    numeric_level = logging.getLevelName(level.upper())
    if not isinstance(numeric_level, int):
        raise ValueError(f"Unknown logging level: {level!r}")

    root = logging.getLogger(_ROOT_LOGGER_NAME)
    root.setLevel(numeric_level)
    formatter = logging.Formatter(LOG_FORMAT)

    if not any(type(h) is logging.StreamHandler for h in root.handlers):
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        root.addHandler(console)

    if log_file is not None:
        log_path = Path(log_file).resolve()
        already_attached = any(
            isinstance(h, logging.FileHandler) and Path(h.baseFilename).resolve() == log_path
            for h in root.handlers
        )
        if not already_attached:
            log_path.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_path, encoding="utf-8")
            file_handler.setFormatter(formatter)
            root.addHandler(file_handler)

    return root.getChild(name)
