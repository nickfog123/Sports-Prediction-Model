# Data dictionary

Definitions of identifiers, codes, and statistics used in the database and
code. Items marked **verify** must be confirmed against real responses in
Phase 2 and this file updated.

## Identifiers

| Name | Type | Format / example | Notes |
|---|---|---|---|
| `player_id` | INTEGER | `201939` | NBA `PERSON_ID`. Stable for a player's whole career |
| `team_id` | INTEGER | `1610612738` | NBA `TEAM_ID`. Stable through relocations and renames |
| `game_id` | TEXT | `'0022300001'` | Always 10 characters. Never convert to int |
| `season` | TEXT | `'2023-24'` | Named after the starting calendar year |
| `season_id` | TEXT | `'22023'` | LeagueGameLog `SEASON_ID`: type digit + start year (**verify**) |
| `season_type` | TEXT | `'Regular Season'` | One of 'Pre Season', 'Regular Season', 'PlayIn', 'Playoffs' |

### Game ID structure (verify)

`0022300001` splits as `00` `2` `23` `00001`:

| Characters (0-based slice) | Meaning |
|---|---|
| `[0:2]` | Always `'00'` |
| `[2]` | Game type: 1 preseason, 2 regular season, 3 All-Star, 4 playoffs, 5 play-in |
| `[3:5]` | Last two digits of the season's start year |
| `[5:10]` | Sequence number within the type and season |

Playoff IDs also encode round, series, and game within the sequence number.
Some newer competitions (e.g. the in-season tournament final) may use other
type digits. Check the distinct prefixes in your data and update
`src.schemas.GAME_ID_TYPE_PREFIXES`.

## Time and clocks

| Name | Meaning |
|---|---|
| `game_date` | Official US Eastern calendar date of the game |
| `*_utc` | UTC timestamp, ISO 8601, e.g. `'2024-01-16T01:30:00Z'` |
| `clock` | Time remaining in the period, raw API string, e.g. `'PT11M45.00S'` |
| `seconds_remaining_period` | `clock` in seconds |
| `elapsed_game_seconds` | Seconds since tip-off. Regulation: 4 x 720 s = 2,880 s; each overtime +300 s |
| `minutes` | Decimal minutes played (34.5 = 34 min 30 s) |
| `information_cutoff_utc` | Latest moment whose information a prediction may use |

## Box-score counting statistics

| Column | Meaning |
|---|---|
| `fgm`, `fga` | Field goals made / attempted (2s and 3s) |
| `fg3m`, `fg3a` | Three-pointers made / attempted |
| `ftm`, `fta` | Free throws made / attempted |
| `oreb`, `dreb`, `reb` | Offensive, defensive, total rebounds |
| `ast` | Assists |
| `stl` | Steals |
| `blk` | Blocks |
| `tov` | Turnovers |
| `pf` | Personal fouls (6 disqualify a player) |
| `pts` | Points |
| `plus_minus` | Team point differential while the player was on court |

Accounting identities (used by `src/processing/validation.py`):

- `pts = 2 (fgm - fg3m) + 3 fg3m + ftm`
- `reb = oreb + dreb`
- `fgm <= fga`, `fg3m <= fg3a`, `ftm <= fta`, `fg3m <= fgm`
- Team minutes = 240 + 25 x (number of overtimes)

## Advanced statistics (standard definitions)

These are the commonly used public definitions, for orientation. The NBA's
own values (from BoxScoreAdvancedV3) may use different estimates; compare
before mixing your computed values with theirs.

| Statistic | Definition |
|---|---|
| Possessions (estimate) | `FGA - OREB + TOV + 0.44 FTA` |
| Pace | Possessions per 48 minutes |
| Offensive rating | Points scored per 100 possessions |
| Defensive rating | Points allowed per 100 possessions |
| eFG% | `(FGM + 0.5 FG3M) / FGA` |
| TS% | `PTS / (2 (FGA + 0.44 FTA))` |
| Usage % | Share of team possessions a player ends (FGA, FT trips, TOV) while on court |
| PIE | NBA "Player Impact Estimate": share of game events credited to a player |

**Verify:** whether percentages from the API are fractions (0.55) or
percents (55.0). Record the answer here: _____.

Sources: Basketball-Reference glossary
(https://www.basketball-reference.com/about/glossary.html); Oliver (2004),
*Basketball on Paper*.

## Codes and enumerations

| Column | Values |
|---|---|
| `games.status` | 'scheduled', 'live', 'final', 'postponed' |
| `win_loss` | 'W', 'L' |
| `is_home`, `is_active`, `is_on_court`, `is_starter`, `is_backtest` | 0 / 1 |
| `sync_history.status` | 'started', 'success', 'partial', 'failed' |
| `possessions.end_reason` | 'made_shot', 'defensive_rebound', 'turnover', 'free_throw', 'end_of_period', 'other' |
| Live `gameStatus` | 3 = final (seen in nba_api sample); 1 = scheduled, 2 = in progress (**verify**) |
| `MATCHUP` | `'BOS vs. NYK'` = BOS at home; `'NYK @ BOS'` = NYK away |

## Play-by-play vocabulary (to fill in, Phase 5)

List every distinct `(action_type, sub_type)` pair you observe and what it
means for possessions, lineups, and statistics.

| action_type | sub_type | Ends possession? | Notes |
|---|---|---|---|
| | | | |

## Synthetic data

Any synthetic value must be marked: files in `data/mock/` with `synthetic`
in the name, fixtures named `synthetic_*`, and a `# SYNTHETIC` comment at
the definition.
