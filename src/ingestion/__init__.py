"""
Data collection from the NBA stats and live APIs (via ``nba_api``).

Responsibilities are split by data source:

players, teams
    Reference data (biographical records, franchise records).
game_logs
    One row per player (or team) per game, from LeagueGameLog /
    PlayerGameLogs.
box_scores, advanced_stats
    Per-game traditional and advanced box scores, season dashboards, shot
    charts.
play_by_play
    Historical event-level data from PlayByPlayV3.
live_feed
    Provisional in-game data from the cdn.nba.com live endpoints.
historical, updater
    Orchestration: full historical backfill and incremental updates.

Rules
-----
* Functions named ``fetch_*`` are the only code that contacts the network.
  Each must check ``config.OFFLINE_MODE`` first and go through
  ``src.utils.api_helpers`` for delays and retries.
* Raw responses are saved to ``data/raw`` before any cleaning, so a cleaning
  bug never forces a re-download.
* Nothing here imports from ``features``, ``models``, or ``simulation``.
* ``nba_api`` is imported inside each ``fetch_*`` function, not at module
  level, so importing this package stays fast and side-effect free.
"""
