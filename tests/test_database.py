"""
Tests for ``src.database``.

All tests use the ``tmp_db_path`` fixture, never the real database.
Remove a ``skip`` marker when you implement the function it covers.
"""

import pytest

from src.database import connection, insert, maintenance, queries  # noqa: F401


@pytest.mark.skip(reason="TODO: implement connection.get_connection")
def test_get_connection_enables_foreign_keys(tmp_db_path):
    """``PRAGMA foreign_keys`` returns 1 on a new connection."""


@pytest.mark.skip(reason="TODO: implement connection.get_connection")
def test_read_only_connection_requires_existing_file(tmp_db_path):
    """Opening a missing file read-only raises FileNotFoundError and creates nothing."""


@pytest.mark.skip(reason="TODO: write schema.sql and implement initialize_schema")
def test_initialize_schema_creates_all_tables(tmp_db_path):
    """``list_tables`` equals ``sorted(src.schemas.TABLE_NAMES)`` after initialization."""


@pytest.mark.skip(reason="TODO: write schema.sql and implement initialize_schema")
def test_initialize_schema_is_idempotent(tmp_db_path):
    """Running ``initialize_schema`` twice raises nothing and changes nothing."""


@pytest.mark.skip(reason="TODO: write schema.sql")
def test_schema_columns_match_schemas_module(tmp_db_path):
    """``PRAGMA table_info`` columns equal ``src.schemas.TABLE_COLUMNS`` for every table."""


@pytest.mark.skip(reason="TODO: write schema.sql")
def test_game_id_keeps_leading_zeros(tmp_db_path):
    """Inserting '0022300001' and reading it back returns the same string."""


@pytest.mark.skip(reason="TODO: implement insert.upsert_dataframe")
def test_upsert_updates_instead_of_duplicating(tmp_db_path):
    """Upserting the same natural key twice leaves one row with the newer values."""


@pytest.mark.skip(reason="TODO: implement insert.upsert_dataframe")
def test_upsert_rejects_unknown_table(tmp_db_path):
    """A table name outside ``TABLE_NAMES`` raises ValueError before any SQL runs."""


@pytest.mark.skip(reason="TODO: implement insert.upsert_dataframe")
def test_upsert_stores_missing_values_as_null(tmp_db_path):
    """NaN / pd.NA in the DataFrame become SQL NULL, not the float NaN."""


@pytest.mark.skip(reason="TODO: write schema.sql")
def test_foreign_key_violation_is_rejected(tmp_db_path):
    """A player game log for an unknown game raises sqlite3.IntegrityError."""


@pytest.mark.skip(reason="TODO: implement queries.get_player_game_logs")
def test_before_date_is_strict(tmp_db_path):
    """Games on ``before_date`` itself are excluded (no same-day leakage)."""


@pytest.mark.skip(reason="TODO: implement maintenance.backup_database")
def test_backup_creates_readable_copy(tmp_db_path, tmp_path):
    """The backup opens and has the same row counts as the source."""
