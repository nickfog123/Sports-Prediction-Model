---
inclusion: always
---

# Mathematical and statistical rules

## Data integrity

- Never fabricate NBA statistics. If a number is not in the database, a
  downloaded file, or a cited source, say it is unknown.
- Clearly label synthetic or mock data: name it `synthetic_*`, mark it with
  a `# SYNTHETIC` comment, store files only in `data/mock/`, and never
  present it as real data.
- Missing values stay missing. Do not fill them with zeros or means unless
  the imputation is an explicit, documented modeling choice.

## No information leakage

- Prevent future information from leaking into historical prediction
  models. Every feature, model fit, and backtest takes an explicit
  information cutoff (`as_of_date` or elapsed game seconds) and uses only
  data strictly before it.
- Season-level aggregates downloaded after the fact (e.g.
  LeagueDashPlayerStats without `date_to_nullable`) contain future games
  and must not be used as historical model inputs.
- Train/test splits are chronological (walk-forward), never random.
- Provisional live statistics (`live_snapshots`) are kept separate from
  finalized historical statistics (`player_game_logs`).

## Reproducibility

- Maintain reproducibility through controlled random seeds. Pass a
  `numpy.random.Generator` (from `np.random.default_rng(seed)`) into every
  function that draws random numbers. Never use `np.random.seed` or the
  global random state.
- Default seed and simulation count come from `src/config.py`.
- Record model name, version, seed, number of simulations, and information
  cutoff with every stored prediction.

## Model evaluation

- Evaluate every predictive model against simpler baselines (season mean,
  rolling mean, naive in-game pace projection) on the same out-of-sample
  rows.
- Never assume a complicated model is inherently superior. A model earns its
  place only by beating the baseline out of sample, by a margin larger than
  its uncertainty.
- Use proper scoring rules (CRPS, log score, Brier score) for distribution
  forecasts and check calibration, not just point accuracy.
- Report uncertainty (Monte Carlo standard error, bootstrap intervals) with
  estimates and comparisons.

## Explanations

- State assumptions explicitly (independence, stationarity, distribution
  families) and say how to test them on the data.
- Derive or cite formulas. Prefer standard references over memory.
