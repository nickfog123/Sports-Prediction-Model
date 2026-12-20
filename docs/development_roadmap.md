# Development roadmap

Work through the phases in order. Each phase lists what to build, where,
the concepts involved, what to read, how to test it, and when it is done.
Tick boxes as you go. Remove the `@pytest.mark.skip` from a test when you
implement the function it covers.

Legend: files are relative to the project root; `module.function` refers to
functions that already exist as stubs.

---

## Phase 1: Environment and database initialization

**Objectives**
- [x] Project skeleton, virtual environment, dependencies, tooling (done by setup).
- [ ] Implement the small utilities everything else depends on.
- [ ] Write the SQL schema and create an empty database.

**Files:** `src/utils/time_utils.py`, `src/utils/file_manager.py`,
`src/processing/validation.py`, `src/database/connection.py`,
`src/database/schema.sql`, `scripts/initialize_database.py`

**Functions to implement**
- [ ] `time_utils.season_from_start_year`, `season_start_year`, `season_range`, `infer_current_season`, `utc_now_iso`
- [ ] `validation.validate_season_format`, `validate_game_id`, `validate_columns`
- [ ] `file_manager.ensure_directories`, `slugify`
- [ ] `connection.database_exists`, `get_connection`, `apply_pragmas`, `managed_connection`, `initialize_schema`, `list_tables`
- [ ] `schema.sql`: `CREATE TABLE` for `teams`, `players`, `games`, `player_game_logs`, `team_game_logs`, `sync_history` first (others can wait for their phase)
- [ ] `scripts/initialize_database.py` `main()`

**Mathematical concepts:** modular arithmetic for season strings
(`(year + 1) % 100`); relational model (keys, foreign keys, normal forms).

**Read**
- Python `sqlite3`: https://docs.python.org/3/library/sqlite3.html
- SQLite `CREATE TABLE`, constraints, STRICT tables: https://www.sqlite.org/lang_createtable.html
- SQLite foreign keys: https://www.sqlite.org/foreignkeys.html
- `docs/database_design.md`
- `pathlib`: https://docs.python.org/3/library/pathlib.html

**Tests**
- [ ] `tests/test_processing.py`: `test_season_from_start_year`, `test_season_range_inclusive`, `test_infer_current_season`
- [ ] `tests/test_database.py`: foreign keys on, read-only requires file, schema creates tables, idempotent, columns match `src/schemas.py`, game ID keeps leading zeros

**Done when:** `python -m scripts.initialize_database` creates
`data/database/nba.db` with the Phase 1 tables, running it twice changes
nothing, and the Phase 1 tests pass.

---

## Phase 2: Historical player game log collection

**Objectives**
- [ ] Download one season of team and player game logs, save raw files,
  clean, validate, and insert them.
- [ ] Then run the full range 2016-17 to the current season.

**Files:** `src/utils/api_helpers.py`, `src/ingestion/teams.py`,
`src/ingestion/players.py`, `src/ingestion/game_logs.py`,
`src/processing/cleaning.py`, `src/processing/validation.py`,
`src/processing/transformation.py`, `src/database/insert.py`,
`src/ingestion/historical.py`, `scripts/download_history.py`,
`src/schemas.py` (`API_TO_DB_COLUMNS`)

**Functions to implement**
- [ ] `api_helpers.check_offline_mode`, `wait_between_requests`, `call_with_retries`, `get_nba_api_version`
- [ ] `teams.get_static_teams`, `build_team_lookup`; `transformation.to_team_records`
- [ ] `game_logs.fetch_player_game_logs`, `fetch_team_game_logs`, `game_log_file_path`, `save_raw_game_logs`, `load_raw_game_logs`
- [ ] `file_manager.save_dataframe`, `load_dataframe`
- [ ] `cleaning.to_snake_case`, `standardize_column_names`, `parse_minutes`, `parse_matchup`, `coerce_types`, `drop_duplicate_rows`, `clean_player_game_logs`, `clean_team_game_logs`
- [ ] `validation.validate_unique_keys`, `check_box_score_identities`, `check_team_totals`, `check_team_minutes`, `check_games_have_two_teams`
- [ ] `transformation.build_games_table`, `to_player_game_log_records`, `to_team_game_log_records`, `to_player_records`
- [ ] `players.get_static_players` (and later `fetch_player_info`, `fetch_player_info_batch`)
- [ ] `insert.upsert_dataframe` and the wrappers for teams, players, games, logs; `insert.record_sync`
- [ ] `historical.download_season`, `download_history`; `scripts/download_history.py` `main()`

**Mathematical concepts:** accounting identities as data checks; exponential
backoff ($t_k = t_0 2^k$); idempotence of upserts.

**Read**
- nba_api README and `LeagueGameLog` docs: https://github.com/swar/nba_api/blob/master/docs/nba_api/stats/endpoints/leaguegamelog.md
- `docs/api_reference.md` (verified parameters and columns)
- pandas nullable dtypes: https://pandas.pydata.org/docs/user_guide/integer_na.html
- SQLite UPSERT: https://www.sqlite.org/lang_upsert.html

**Tests**
- [ ] Offline-mode, retry, and parameter tests in `tests/test_ingestion.py` (use `monkeypatch`, no network)
- [ ] `test_to_snake_case`, `test_parse_minutes`, `test_parse_matchup`, `test_validate_game_id_rejects_integers`
- [ ] Upsert tests in `tests/test_database.py`
- [ ] Build the `synthetic_player_game_logs` fixture in `tests/conftest.py`; enable the identity and games-table tests
- [ ] Manual: after downloading 2016-17, every game has two team rows; summed player points equal team points

**Done when:** all seasons from 2016-17 to the current one are stored, every
download is recorded in `sync_history`, re-running a season writes no
duplicates, and all validation checks report zero hard failures (soft
discrepancies documented).

---

## Phase 3: Incremental database updates

**Objectives**
- [ ] Update the current season with only new games, plus a short
  look-back for stat corrections.
- [ ] Back up the database before each update.

**Files:** `src/ingestion/updater.py`, `src/ingestion/game_logs.py`,
`src/database/queries.py`, `src/database/maintenance.py`,
`scripts/update_database.py`

**Functions to implement**
- [ ] `game_logs.fetch_player_game_logs_by_date`
- [ ] `queries.get_latest_game_date`, `get_existing_game_ids`, `get_games`, `get_sync_history`
- [ ] `updater.find_missing_game_dates`, `update_game_logs`, `run_incremental_update`
- [ ] `maintenance.backup_database`, `check_integrity`, `get_table_row_counts`
- [ ] `time_utils.to_eastern_date`; `scripts/update_database.py` `main()`

**Mathematical concepts:** set difference (stored versus available games);
time zones and date boundaries.

**Read**
- `zoneinfo`: https://docs.python.org/3/library/zoneinfo.html
- SQLite backup API: https://docs.python.org/3/library/sqlite3.html#sqlite3.Connection.backup
- Windows Task Scheduler basics (for a daily run)

**Tests**
- [ ] `test_backup_creates_readable_copy`
- [ ] Unit test for `find_missing_game_dates` with a temporary database
- [ ] Manual: running the update twice in a row writes zero new rows the second time

**Done when:** one command brings the database current, is safe to repeat,
and leaves a backup and `sync_history` entries.

---

## Phase 4: Live game data collection

**Objectives**
- [ ] Poll the live scoreboard and box scores during games; store raw JSON
  and provisional snapshots separately from final data.
- [ ] Hand games over to the updater when they become final.

**Files:** `src/ingestion/live_feed.py`, `src/ingestion/updater.py`,
`src/database/insert.py`, `src/database/maintenance.py`,
`scripts/monitor_live_games.py`, `src/database/schema.sql`
(`live_snapshots`)

**Functions to implement**
- [ ] `live_feed.fetch_scoreboard`, `fetch_live_box_score`, `fetch_live_play_by_play`, `save_live_payload`, `parse_scoreboard_games`, `parse_live_player_stats`, `poll_live_games`
- [ ] `file_manager.save_json`, `load_json`; `time_utils.parse_iso8601_duration`
- [ ] `insert.insert_live_snapshots`; `queries.get_live_snapshots`
- [ ] `updater.finalize_completed_games`; `maintenance.prune_live_snapshots`

**Mathematical concepts:** sampling a continuous process at discrete times
(what a 30-second poll can and cannot capture).

**Read**
- `docs/api_reference.md`, Live endpoints
- nba_api live docs: https://github.com/swar/nba_api/tree/master/docs/nba_api/live/endpoints

**Tests**
- [ ] `test_parse_scoreboard_games_on_saved_payload` with a saved real payload (or a clearly labelled synthetic one)
- [ ] `test_parse_iso8601_duration`
- [ ] Manual: run the poller for one full game night; confirm snapshots exist and final logs arrive the next day

**Done when:** a full night of games is captured without the poller
crashing, raw payloads are on disk, and finalized games are promoted.

---

## Phase 5: Historical play-by-play collection

**Objectives**
- [ ] Download and store play-by-play for every final game, resumably.
- [ ] Document the action vocabulary.

**Files:** `src/ingestion/play_by_play.py`, `src/ingestion/box_scores.py`,
`src/ingestion/historical.py`, `src/processing/cleaning.py`,
`src/processing/transformation.py`, `src/database/schema.sql`
(`play_by_play`), `docs/data_dictionary.md`

**Functions to implement**
- [ ] `play_by_play.fetch_play_by_play`, `play_by_play_file_path`, `save_raw_play_by_play`, `load_raw_play_by_play`, `fetch_play_by_play_for_games`
- [ ] `box_scores.fetch_box_score_traditional`, `box_score_file_path`, `save_raw_box_score`, `fetch_box_scores_for_games` (needed for starters)
- [ ] `cleaning.clean_play_by_play`; `time_utils.elapsed_game_seconds`; `transformation.to_play_by_play_records`
- [ ] `queries.get_games_missing_data`; `insert.insert_play_by_play`
- [ ] `historical.download_season_play_by_play`

**Mathematical concepts:** event sequences and ordering; mapping
(period, clock) to a continuous time axis.

**Read**
- `docs/api_reference.md`, PlayByPlayV3 (open questions)
- Kubatko et al. (2007) on possessions and play-by-play

**Tests**
- [ ] `test_elapsed_game_seconds`
- [ ] Per game: the last row's score equals `games.home_score` / `away_score`
- [ ] `(game_id, action_number)` is unique across all stored games

**Done when:** play-by-play exists for every final game in the database,
open questions in `docs/api_reference.md` are answered, and the action
vocabulary table in `docs/data_dictionary.md` is filled in.

---

## Phase 6: Historical game reconstruction

**Objectives**
- [ ] Rebuild lineups, player stints, and possessions from play-by-play.
- [ ] Rebuild the game state at any moment (for replay).

**Files:** `src/processing/lineups.py`, `src/processing/possessions.py`,
`src/processing/game_reconstruction.py`, `src/database/insert.py`,
`src/database/schema.sql` (`player_stints`, `possessions`)

**Functions to implement**
- [ ] `lineups.lineup_key`, `get_game_starters`, `infer_period_starters`, `track_lineups`, `build_player_stints`
- [ ] `possessions.estimate_possessions`, `identify_possession_ends`, `assign_possession_numbers`, `build_possessions`
- [ ] `game_reconstruction.accumulate_player_stats`, `game_state_at`, `reconstruct_game`, `compare_with_box_score`
- [ ] `insert.insert_player_stints`, `insert_possessions`

**Mathematical concepts:** state machines; invariants (five players per
team, points conserved); measurement error between two data sources.

**Read**
- Oliver (2004), *Basketball on Paper*, possession chapters
- Any public write-up on period-starter inference from play-by-play (search
  "NBA play-by-play lineup reconstruction")

**Tests**
- [ ] `test_estimate_possessions_simple_case`
- [ ] Build `synthetic_play_by_play`; enable `test_lineups_always_have_five_players`
- [ ] Across many games: distribution of |stint minutes - box-score minutes|
- [ ] Play-by-play possession count versus `estimate_possessions` from the box score

**Done when:** for nearly every game, reconstructed points match the box
score exactly and stint minutes match within a stated tolerance, with the
failure rate measured and documented.

---

## Phase 7: Exploratory statistical analysis

**Objectives**
- [ ] Understand the data before modelling it.

**Files:** `notebooks/01_data_exploration.ipynb`,
`notebooks/02_player_analysis.ipynb`,
`notebooks/03_statistical_analysis.ipynb`, `results/figures/`

**Functions to implement:** none required in `src/`. Write analysis code in
the notebooks. Move anything you reuse into `src/` with tests.

**Mathematical concepts:** descriptive statistics; distributions (Poisson,
negative binomial, normal); overdispersion; correlation; autocorrelation;
stabilization rates of statistics; regression to the mean.

**Read**
- *Bayesian Data Analysis* ch. 1-2 (Gelman et al.)
- pandas user guide, "Group by": https://pandas.pydata.org/docs/user_guide/groupby.html
- seaborn tutorial: https://seaborn.pydata.org/tutorial.html

**Tests:** sanity checks in the notebooks (row counts, no duplicated keys,
no impossible values).

**Done when:** you can state, with figures, how points are distributed, how
variance relates to the mean, how minutes and usage relate to scoring, and
how quickly per-game averages stabilize.

---

## Phase 8: Feature engineering

**Objectives**
- [ ] Build leakage-safe features at any cutoff date.

**Files:** `src/features/*.py`, `src/database/queries.py`

**Functions to implement**
- [ ] `queries.get_player_game_logs`, `get_team_game_logs` (strict `before_date`)
- [ ] `player_features.rolling_player_averages`, `exponentially_weighted_rates`, `rest_and_schedule_features`, `build_player_feature_matrix`
- [ ] `team_features.team_pace`, `team_efficiency`, `build_team_feature_matrix`
- [ ] `matchup_features.opponent_allowed_rates`, `expected_game_pace`, `build_matchup_features`
- [ ] `rotation_features.minutes_distribution`, `on_court_probability_by_time`, `rotation_stability`
- [ ] `game_state_features.*`

**Mathematical concepts:** moving averages; exponential smoothing; ratio
estimators (sum of numerators over sum of denominators); look-ahead bias.

**Read**
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, ch. 8
  (exponential smoothing): https://otexts.com/fpp3/

**Tests**
- [ ] `test_before_date_is_strict`
- [ ] `test_rolling_average_ignores_future_games`, `test_rolling_average_matches_hand_calculation`, `test_ewm_per_minute_weights_numerator_and_denominator`

**Done when:** every feature function takes a cutoff, the "append future
rows" test passes for each, and a feature matrix for any past date builds
in reasonable time.

---

## Phase 9: Baseline prediction models

**Objectives**
- [ ] Establish the scores every later model must beat.

**Files:** `src/models/baseline.py`, `src/evaluation/metrics.py`,
`src/evaluation/backtesting.py`, `notebooks/04_model_development.ipynb`,
`scripts/run_backtest.py`

**Functions to implement**
- [ ] `baseline.season_average_baseline`, `rolling_average_baseline`, `fit_count_distribution`, `baseline_quantiles`
- [ ] `metrics.mean_absolute_error`, `root_mean_squared_error`, `crps_from_samples`, `pinball_loss`
- [ ] `backtesting.walk_forward_dates`, `run_backtest`

**Mathematical concepts:** method of moments; Poisson and negative-binomial
distributions; proper scoring rules; walk-forward validation.

**Read**
- Gneiting & Raftery (2007), sections 1-4
- SciPy `stats.nbinom`: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nbinom.html

**Tests**
- [ ] `test_season_average_baseline_uses_only_past_games`, `test_negative_binomial_recovers_parameters`
- [ ] `test_crps_of_point_mass_equals_absolute_error`, `test_walk_forward_never_trains_on_future`

**Future dependency (optional):** scikit-learn for regularized regression
baselines.

**Done when:** a backtest over at least one full season reports MAE, RMSE,
and CRPS for each baseline, saved in `results/backtests/`.

---

## Phase 10: Bayesian statistical models

**Objectives**
- [ ] Component models with partial pooling: shooting, usage, fouls,
  minutes.

**Files:** `src/models/shooting.py`, `src/models/usage.py`,
`src/models/fouls.py`, `src/models/minutes.py`,
`src/analytics/uncertainty.py`

**Functions to implement**
- [ ] `shooting.fit_shooting_prior`, `posterior_make_probability`, `fit_shot_mix`
- [ ] `usage.fit_usage_model`, `lineup_usage_shares`
- [ ] `fouls.fit_foul_rates`, `foul_out_probability`, `fit_foul_trouble_benching`
- [ ] `minutes.fit_minutes_model`, `predict_minutes_distribution`, `sample_minutes`
- [ ] `uncertainty.credible_interval`, `bootstrap_interval`

**Mathematical concepts:** conjugate priors (Beta-Binomial, Gamma-Poisson,
Dirichlet-Multinomial); empirical Bayes; hierarchical models; shrinkage;
posterior predictive checks.

**Read**
- *Bayesian Data Analysis* ch. 2, 5 (hierarchical models), 6 (model checking)
- Efron & Morris (1975), "Data analysis using Stein's estimator and its
  generalizations", *JASA* 70(350)

**Tests**
- [ ] `test_beta_binomial_posterior_mean`, `test_usage_shares_sum_to_one`, `test_foul_out_probability_is_monotone`
- [ ] Parameter recovery on synthetic data generated with known parameters

**Done when:** each component model beats its naive counterpart (e.g. raw
player percentage) out of sample, with uncertainty reported.

---

## Phase 11: Monte Carlo simulation

**Objectives**
- [ ] Possession-level simulator producing joint player distributions.

**Files:** `src/simulation/*.py`, `src/models/pace.py`,
`src/models/substitutions.py`, `src/analytics/probability.py`,
`src/analytics/correlation.py`, `scripts/run_simulation.py`

**Functions to implement**
- [ ] `pace.fit_possession_duration`, `expected_remaining_possessions`, `sample_possession_duration`
- [ ] `substitutions.fit_stint_durations`, `substitution_hazard`, `sample_substitutions`, `remaining_minutes_from_substitutions`
- [ ] `game_state.*`, `possession_engine.*`, `overtime.*`
- [ ] `monte_carlo.make_rng`, `simulate_game`, `run_simulations`
- [ ] `distributions.summarize_samples`, `empirical_cdf`, `empirical_pmf`
- [ ] `probability.probability_over_under`, `joint_probability`; `correlation.*`
- [ ] `insert.insert_predictions`; `scripts/run_simulation.py` `main()`

**Mathematical concepts:** Markov chains and semi-Markov processes; survival
analysis and censoring; Monte Carlo estimation and standard error;
pseudo-random number streams.

**Read**
- Robert & Casella, *Monte Carlo Statistical Methods*, ch. 3
- NumPy random Generator and SeedSequence: https://numpy.org/doc/stable/reference/random/index.html

**Tests**
- [ ] `test_same_seed_gives_identical_results`, `test_different_seeds_give_different_results`, `test_simulated_game_always_ends_with_a_winner`, `test_summarize_samples_on_known_array`, `test_needs_overtime_only_when_tied`, `test_over_under_push_sum_to_one`
- [ ] Simulated league averages (pace, points, overtime rate) match history

**Done when:** 10,000 simulations of a game run reproducibly, simulated
aggregate statistics match historical ones, and pre-game simulated
distributions beat the Phase 9 baselines on CRPS.

---

## Phase 12: Historical backtesting

**Objectives**
- [ ] Full walk-forward evaluation, calibration, in-game replay, and market
  comparison.

**Files:** `src/evaluation/*.py`, `src/analytics/odds_math.py`,
`notebooks/05_model_evaluation.ipynb`, `scripts/run_backtest.py`

**Functions to implement**
- [ ] `metrics.log_score`, `brier_score`
- [ ] `calibration.pit_values`, `reliability_table`, `interval_coverage`
- [ ] `backtesting.compare_to_baseline`
- [ ] `historical_replay.replay_game`, `naive_pace_projection`, `replay_many_games`
- [ ] `odds_math.american_to_decimal`, `implied_probability`, `remove_vig`, `expected_value`

**Mathematical concepts:** calibration and sharpness; PIT; paired
comparisons; block bootstrap; implied probability and overround.

**Read**
- Gneiting, Balabdaoui & Raftery (2007), "Probabilistic forecasts,
  calibration and sharpness", *JRSS B* 69(2)
- Štrumbelj (2014), "On determining probability forecasts from betting
  odds", *International Journal of Forecasting* 30(4)

**Tests**
- [ ] `test_brier_score_perfect_forecast_is_zero`, `test_pit_is_uniform_for_correct_model`, `test_american_to_decimal`, `test_remove_vig_sums_to_one`

**Done when:** a written evaluation (notebook 05) reports model versus
baselines with intervals, calibration plots, and replay curves, on a
held-out season not used for any tuning.

---

## Phase 13: Dashboard development

**Objectives**
- [ ] Read-only interactive views of live games, players, simulations, and
  model performance.

**Files:** `dashboard/*.py`

**Functions to implement:** every `load_*` and `render_*` function in
`dashboard/`; `dashboard/app.py` `main()`.

**Future dependencies:** streamlit, plotly (add to `requirements.txt` when
you start this phase).

**Mathematical concepts:** visualizing uncertainty (fan charts, CDFs,
interval bands).

**Read**
- Streamlit docs: https://docs.streamlit.io/
- Plotly Python: https://plotly.com/python/

**Tests:** `load_*` functions against a temporary database; manual UI checks.

**Done when:** the dashboard runs locally from a clean checkout, shows live
data during games, and never writes to the database.

---

## Phase 14: Performance optimization

**Objectives**
- [ ] Make simulation and queries fast enough for live use, without
  changing results.

**Files:** whichever profiling shows are slow (likely
`src/simulation/possession_engine.py`, `src/simulation/game_state.py`,
`src/features/*.py`).

**Functions to implement:** vectorized or compiled versions of hot paths,
keeping the original as a reference implementation for tests.

**Future dependencies (evaluate, do not assume):** numba, duckdb, polars.

**Mathematical concepts:** algorithmic complexity; vectorization; variance
reduction (antithetic variates, common random numbers) to need fewer
simulations.

**Read**
- Python `cProfile`: https://docs.python.org/3/library/profile.html
- Numba 5-minute guide: https://numba.readthedocs.io/en/stable/user/5minguide.html
- SQLite query planner: https://www.sqlite.org/queryplanner.html

**Tests:** optimized and reference implementations give identical results
for the same seed; benchmark timings recorded before and after.

**Done when:** a 10,000-run in-game simulation finishes within the live
polling interval and all tests still pass.
