"""
Feature engineering: turn stored history into model inputs.

Every feature function takes an explicit information cutoff (``as_of_date``
or ``elapsed_seconds``) and may use only data strictly before it. This is
the single most important rule in the project: a feature computed with
future data makes every downstream result meaningless.

Features read from the database or from DataFrames. They never call the
network and never import from ``src.ingestion``.

Status: planned (Phase 8). Signatures and objectives only.
"""
