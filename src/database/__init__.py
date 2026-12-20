"""
SQLite storage layer.

Modules
-------
connection
    Open connections, apply PRAGMAs, and execute ``schema.sql``.
queries
    Read-only SELECT helpers that return pandas DataFrames.
insert
    Insert and upsert helpers that write validated DataFrames.
maintenance
    Backups, integrity checks, row counts, and pruning of provisional data.

Nothing in this package opens a database at import time.
"""
