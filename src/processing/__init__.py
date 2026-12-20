"""
Turn raw API data into clean, validated, database-shaped tables.

Pipeline for every data source::

    raw DataFrame --cleaning--> typed, deduplicated
                  --validation--> checked (raises on bad data)
                  --transformation--> database columns (src.schemas)

Event-level reconstruction modules build derived tables from play-by-play:

possessions
    Split a game's actions into possessions.
lineups
    Track the ten players on court and derive player stints.
game_reconstruction
    Rebuild the full game state at any moment of a historical game.

Every function here is pure: DataFrames in, DataFrames out, no network and
no database access. That makes each step testable with small synthetic
inputs.
"""
