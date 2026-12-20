# NBA API endpoint reference

All data comes through the [`nba_api`](https://github.com/swar/nba_api)
package, which wraps two NBA services:

| Service | Base URL (from nba_api source) | Used for |
|---|---|---|
| Stats API | `https://stats.nba.com/stats/{endpoint}` | Historical data |
| Live data CDN | `https://cdn.nba.com/static/json/liveData/{endpoint}` | Games in progress |

## How this document was verified

- **Installed version:** `nba_api 1.12.0` in `.venv` (Python 3.14.8).
- **Method:** offline introspection with network sockets disabled. For each
  endpoint class: `inspect.signature(cls.__init__)` for parameters and
  defaults, the class attributes `endpoint` / `endpoint_url`, and the
  `expected_data` dictionary for data-set names and columns. Parameter
  values were read from `nba_api.stats.library.parameters`.
- **Cross-check:** the official docs in the nba_api repository
  (`docs/nba_api/stats/endpoints/leaguegamelog.md`,
  `docs/nba_api/live/endpoints/playbyplay.md`).
- **No requests were sent.** Anything that depends on a real response is
  marked **Unverified** below.

Notes that apply to every stats endpoint:

- Every constructor also accepts `proxy=None`, `headers=None`, `timeout=30`,
  `get_request=True`. Constructing the object sends the request
  immediately (because `get_request=True`).
- Results: `.get_data_frames()` (list of DataFrames, in `expected_data`
  order), `.get_dict()`, `.get_json()`, `.get_normalized_dict()`, and named
  data-set attributes.
- Default `season` arguments are computed by nba_api at import time from
  the current date (`'2026-27'` when this was verified). Always pass the
  season explicitly.
- stats.nba.com publishes no rate limit. Requests from some cloud IP ranges
  are known to time out. Use `config.REQUEST_DELAY_SECONDS` and retries.
  **Unverified:** any specific safe request rate.

## Accepted parameter values (nba_api 1.12.0)

| Parameter class | Values |
|---|---|
| `SeasonType` | 'Regular Season', 'Pre Season', 'PlayIn' |
| `SeasonTypePlayoffs` | `SeasonType` + 'Playoffs' |
| `SeasonTypeAllStar` | `SeasonTypePlayoffs` + 'All Star' |
| `SeasonTypeNullable` | `SeasonTypePlayoffs` values or '' |
| `PlayerOrTeamAbbreviation` | 'P', 'T' (default 'T') |
| `PerModeDetailed` | 'Totals', 'PerGame', 'MinutesPer', 'Per48', 'Per40', 'Per36', 'PerMinute', 'PerPossession', 'PerPlay', 'Per100Possessions', 'Per100Plays' |
| `MeasureTypeDetailedDefense` | 'Base', 'Advanced', 'Misc', 'Four Factors', 'Scoring', 'Opponent', 'Usage', 'Defense' |
| `MeasureTypePlayerGameLogs` | 'Base', 'Advanced', 'Misc', 'Scoring', 'Usage' |
| `ContextMeasureSimple` | 'PTS' (default), 'FGM', 'FGA', 'FG_PCT', 'FG3M', 'FG3A', 'FG3_PCT', 'EFG_PCT', 'TS_PCT', 'PTS_FB', 'PTS_OFF_TOV', 'PTS_2ND_CHANCE' |

**Unverified:** whether `LeagueGameLog` accepts 'PlayIn'. The library's
`SeasonTypeAllStar` includes it, but the endpoint documentation's regex
(last validated 2020) lists only Regular Season, Pre Season, Playoffs, and
All Star.

---

## Historical endpoints

### LeagueGameLog

- **Purpose:** every player's (or team's) box-score line for every game of
  a season, in one request. Primary source for the historical backfill.
- **Import:** `from nba_api.stats.endpoints import leaguegamelog` ->
  `leaguegamelog.LeagueGameLog`
- **Endpoint:** `leaguegamelog`
- **Important parameters:**

  | Parameter | Default | Notes |
  |---|---|---|
  | `season` | current season | '2023-24' |
  | `season_type_all_star` | 'Regular Season' | |
  | `player_or_team_abbreviation` | 'T' | 'P' for players |
  | `date_from_nullable`, `date_to_nullable` | '' | Date filter |
  | `direction` | 'ASC' | |
  | `sorter` | 'DATE' | |
  | `counter` | 0 | |
  | `league_id` | '00' | NBA |

- **Expected output:** data set `LeagueGameLog` with columns `SEASON_ID`,
  `TEAM_ID`, `TEAM_ABBREVIATION`, `TEAM_NAME`, `GAME_ID`, `GAME_DATE`,
  `MATCHUP`, `WL`, `MIN`, `FGM`, `FGA`, `FG_PCT`, `FG3M`, `FG3A`, `FG3_PCT`,
  `FTM`, `FTA`, `FT_PCT`, `OREB`, `DREB`, `REB`, `AST`, `STL`, `BLK`,
  `TOV`, `PF`, `PTS`, `PLUS_MINUS`, `VIDEO_AVAILABLE`.
- **Unverified:** the column list above is nba_api's documented team-mode
  output. Player mode ('P') is expected to add `PLAYER_ID` and
  `PLAYER_NAME`; confirm on the first response. Also confirm the date
  format expected by the date filters and the format of `GAME_DATE`.

### PlayerGameLogs

- **Purpose:** player game logs with rich filters (date window, player,
  team, opponent). Used for incremental updates.
- **Import:** `from nba_api.stats.endpoints import playergamelogs` ->
  `playergamelogs.PlayerGameLogs`
- **Endpoint:** `playergamelogs`
- **Important parameters:** `season_nullable` (default current season),
  `season_type_nullable` (''), `player_id_nullable`, `team_id_nullable`,
  `date_from_nullable`, `date_to_nullable`, `opp_team_id_nullable`,
  `last_n_games_nullable`, `measure_type_player_game_logs_nullable` (None),
  `per_mode_simple_nullable`, `league_id_nullable` ('00'). Also accepts
  `game_segment_nullable`, `location_nullable`, `month_nullable`,
  `outcome_nullable`, `po_round_nullable`, `period_nullable`,
  `season_segment_nullable`, `shot_clock_range_nullable`,
  `vs_conference_nullable`, `vs_division_nullable`.
- **Expected output:** data set `PlayerGameLogs`: `SEASON_YEAR`,
  `PLAYER_ID`, `PLAYER_NAME`, `TEAM_ID`, `TEAM_ABBREVIATION`, `TEAM_NAME`,
  `GAME_ID`, `GAME_DATE`, `MATCHUP`, `WL`, `MIN`, `FGM`, `FGA`, `FG_PCT`,
  `FG3M`, `FG3A`, `FG3_PCT`, `FTM`, `FTA`, `FT_PCT`, `OREB`, `DREB`, `REB`,
  `AST`, `TOV`, `STL`, `BLK`, `BLKA`, `PF`, `PFD`, `PTS`, `PLUS_MINUS`,
  `NBA_FANTASY_PTS`, `DD2`, `TD3`, and a `*_RANK` column for most of these.
- **Differences from LeagueGameLog:** `SEASON_YEAR` instead of `SEASON_ID`;
  extra `BLKA`, `PFD`, fantasy and rank columns. **Unverified:** whether
  `MIN` is decimal here versus whole minutes in LeagueGameLog.

### CommonPlayerInfo

- **Purpose:** biographical details for one player.
- **Import:** `from nba_api.stats.endpoints import commonplayerinfo` ->
  `commonplayerinfo.CommonPlayerInfo`
- **Endpoint:** `commonplayerinfo`
- **Important parameters:** `player_id` (required), `league_id_nullable` ('00').
- **Expected output:** three data sets.
  - `CommonPlayerInfo`: `PERSON_ID`, `FIRST_NAME`, `LAST_NAME`,
    `DISPLAY_FIRST_LAST`, `DISPLAY_LAST_COMMA_FIRST`, `DISPLAY_FI_LAST`,
    `PLAYER_SLUG`, `BIRTHDATE`, `SCHOOL`, `COUNTRY`, `LAST_AFFILIATION`,
    `HEIGHT`, `WEIGHT`, `SEASON_EXP`, `JERSEY`, `POSITION`, `ROSTERSTATUS`,
    `TEAM_ID`, `TEAM_NAME`, `TEAM_ABBREVIATION`, `TEAM_CODE`, `TEAM_CITY`,
    `PLAYERCODE`, `FROM_YEAR`, `TO_YEAR`, `DLEAGUE_FLAG`, `NBA_FLAG`,
    `GAMES_PLAYED_FLAG`, `DRAFT_YEAR`, `DRAFT_ROUND`, `DRAFT_NUMBER`.
  - `AvailableSeasons`: `SEASON_ID`.
  - `PlayerHeadlineStats`: `PLAYER_ID`, `PLAYER_NAME`, `TimeFrame`, `PTS`,
    `AST`, `REB`, `PIE`.
- **Unverified:** formats of `HEIGHT` ('6-8' expected), `BIRTHDATE`, and the
  'Undrafted' text in draft fields.

### CommonAllPlayers

- **Purpose:** every player known to the stats API, in one request.
- **Import:** `from nba_api.stats.endpoints import commonallplayers` ->
  `commonallplayers.CommonAllPlayers`
- **Endpoint:** `commonallplayers`
- **Important parameters:** `is_only_current_season` (0), `league_id`
  ('00'), `season` (current season).
- **Expected output:** data set `CommonAllPlayers`: `PERSON_ID`,
  `DISPLAY_LAST_COMMA_FIRST`, `DISPLAY_FIRST_LAST`, `ROSTERSTATUS`,
  `FROM_YEAR`, `TO_YEAR`, `PLAYERCODE`, `PLAYER_SLUG`, `TEAM_ID`,
  `TEAM_CITY`, `TEAM_NAME`, `TEAM_ABBREVIATION`, `TEAM_CODE`, `TEAM_SLUG`,
  `GAMES_PLAYED_FLAG`, `OTHERLEAGUE_EXPERIENCE_CH`.
- `TEAM_ID` is the current team only.

### BoxScoreTraditionalV3

- **Purpose:** full traditional box score of one game, including players who
  did not play and starter / bench splits.
- **Import:** `from nba_api.stats.endpoints import boxscoretraditionalv3` ->
  `boxscoretraditionalv3.BoxScoreTraditionalV3`
- **Endpoint:** `boxscoretraditionalv3`
- **Important parameters:** `game_id` (required); `start_period`,
  `end_period`, `start_range`, `end_range`, `range_type` (all default '0').
- **Expected output (camelCase columns):**
  - `PlayerStats`: `gameId`, `teamId`, `teamCity`, `teamName`,
    `teamTricode`, `teamSlug`, `personId`, `firstName`, `familyName`,
    `nameI`, `playerSlug`, `position`, `comment`, `jerseyNum`, `minutes`,
    `fieldGoalsMade`, `fieldGoalsAttempted`, `fieldGoalsPercentage`,
    `threePointersMade`, `threePointersAttempted`,
    `threePointersPercentage`, `freeThrowsMade`, `freeThrowsAttempted`,
    `freeThrowsPercentage`, `reboundsOffensive`, `reboundsDefensive`,
    `reboundsTotal`, `assists`, `steals`, `blocks`, `turnovers`,
    `foulsPersonal`, `points`, `plusMinusPoints`, `homeTeamId`,
    `awayTeamId`.
  - `TeamStats`: team-level equivalents (no person columns).
  - `TeamStarterBenchStats`: team stats split by `startersBench`.
- **Unverified:** the `minutes` string format; whether a filled `position`
  reliably marks starters; meaning of the range parameters.

### BoxScoreAdvancedV3

- **Purpose:** per-game advanced metrics for players and teams.
- **Import:** `from nba_api.stats.endpoints import boxscoreadvancedv3` ->
  `boxscoreadvancedv3.BoxScoreAdvancedV3`
- **Endpoint:** `boxscoreadvancedv3`
- **Important parameters:** same as BoxScoreTraditionalV3.
- **Expected output:**
  - `PlayerStats`: identity columns as above, plus `minutes`,
    `estimatedOffensiveRating`, `offensiveRating`,
    `estimatedDefensiveRating`, `defensiveRating`, `estimatedNetRating`,
    `netRating`, `assistPercentage`, `assistToTurnover`, `assistRatio`,
    `offensiveReboundPercentage`, `defensiveReboundPercentage`,
    `reboundPercentage`, `turnoverRatio`, `effectiveFieldGoalPercentage`,
    `trueShootingPercentage`, `usagePercentage`,
    `estimatedUsagePercentage`, `estimatedPace`, `pace`, `pacePer40`,
    `possessions`, `PIE`, `homeTeamId`, `awayTeamId`.
  - `TeamStats`: same metrics plus `estimatedTeamTurnoverPercentage`.
- **Unverified:** percent scale (fraction or 0-100).

### PlayByPlayV3

- **Purpose:** every recorded action of a historical game.
- **Import:** `from nba_api.stats.endpoints import playbyplayv3` ->
  `playbyplayv3.PlayByPlayV3`
- **Endpoint:** `playbyplayv3`
- **Important parameters:** `game_id` (required), `start_period` ('0'),
  `end_period` ('0').
- **Expected output:**
  - `PlayByPlay`: `gameId`, `actionNumber`, `clock`, `period`, `teamId`,
    `teamTricode`, `personId`, `playerName`, `playerNameI`, `xLegacy`,
    `yLegacy`, `shotDistance`, `shotResult`, `isFieldGoal`, `scoreHome`,
    `scoreAway`, `pointsTotal`, `location`, `description`, `actionType`,
    `subType`, `videoAvailable`, `actionId`.
  - `AvailableVideo`: `videoAvailable`.
- **Not in V3** (present in the live play-by-play): `possession`,
  `assistPersonId`, `foulDrawnPersonId`, `qualifiers`. V3 has no shot-value
  column either, so `play_by_play.shot_value` must be derived (e.g. from
  `actionType` / `description`).
- **Unverified:** that '0' periods means "all periods"; `actionNumber`
  uniqueness; `clock` format; how substitutions encode the incoming and
  outgoing player; whether scores are blank on non-scoring rows.

### LeagueDashPlayerStats

- **Purpose:** league-wide player aggregates over a season or date window.
- **Import:** `from nba_api.stats.endpoints import leaguedashplayerstats` ->
  `leaguedashplayerstats.LeagueDashPlayerStats`
- **Endpoint:** `leaguedashplayerstats`
- **Important parameters:** `season`, `season_type_all_star`
  ('Regular Season'), `measure_type_detailed_defense` ('Base'),
  `per_mode_detailed` ('Totals'), `date_from_nullable`, `date_to_nullable`,
  `last_n_games` ('0'), `team_id_nullable`, `opponent_team_id` (0),
  `pace_adjust` ('N'), `plus_minus` ('N'), `rank` ('N'), `month` ('0'),
  `period` ('0'), plus many `*_nullable` filters (conference, division,
  draft, height, weight, position, starter_bench, location, outcome, ...).
- **Expected output:** data set `LeagueDashPlayerStats`: `PLAYER_ID`,
  `PLAYER_NAME`, `TEAM_ID`, `TEAM_ABBREVIATION`, `AGE`, `GP`, `W`, `L`,
  `W_PCT`, `MIN`, counting stats and percentages, `BLKA`, `PFD`,
  `PLUS_MINUS`, `NBA_FANTASY_PTS`, `DD2`, `TD3`, `*_RANK` columns, `CFID`,
  `CFPARAMS`.
- **Leakage warning:** without `date_to_nullable`, results include games
  after any historical prediction date.
- **Unverified:** column names for `measure_type_detailed_defense='Advanced'`
  (nba_api lists only the Base columns); how traded players appear.

### LeagueDashTeamStats

- **Purpose:** league-wide team aggregates.
- **Import:** `from nba_api.stats.endpoints import leaguedashteamstats` ->
  `leaguedashteamstats.LeagueDashTeamStats`
- **Endpoint:** `leaguedashteamstats`
- **Important parameters:** same core parameters as LeagueDashPlayerStats
  (no player-specific filters such as college, country, draft, height,
  weight).
- **Expected output:** data set `LeagueDashTeamStats`: `TEAM_ID`,
  `TEAM_NAME`, `GP`, `W`, `L`, `W_PCT`, `MIN`, counting stats and
  percentages, `BLKA`, `PFD`, `PLUS_MINUS`, `*_RANK` columns, `CFID`,
  `CFPARAMS`.
- **Unverified:** Advanced-mode columns.

### ShotChartDetail

- **Purpose:** location and outcome of every field-goal attempt.
- **Import:** `from nba_api.stats.endpoints import shotchartdetail` ->
  `shotchartdetail.ShotChartDetail`
- **Endpoint:** `shotchartdetail`
- **Important parameters:** `team_id` (required; 0 = all teams), `player_id`
  (required), `season_nullable` (''), `season_type_all_star`
  ('Regular Season'), `context_measure_simple` ('PTS'), `game_id_nullable`,
  `date_from_nullable`, `date_to_nullable`, `period` ('0'),
  `last_n_games` ('0'), `opponent_team_id` (0), and other `*_nullable`
  filters.
- **Expected output:**
  - `Shot_Chart_Detail`: `GRID_TYPE`, `GAME_ID`, `GAME_EVENT_ID`,
    `PLAYER_ID`, `PLAYER_NAME`, `TEAM_ID`, `TEAM_NAME`, `PERIOD`,
    `MINUTES_REMAINING`, `SECONDS_REMAINING`, `EVENT_TYPE`, `ACTION_TYPE`,
    `SHOT_TYPE`, `SHOT_ZONE_BASIC`, `SHOT_ZONE_AREA`, `SHOT_ZONE_RANGE`,
    `SHOT_DISTANCE`, `LOC_X`, `LOC_Y`, `SHOT_ATTEMPTED_FLAG`,
    `SHOT_MADE_FLAG`, `GAME_DATE`, `HTM`, `VTM`.
  - `LeagueAverages`: `GRID_TYPE`, `SHOT_ZONE_BASIC`, `SHOT_ZONE_AREA`,
    `SHOT_ZONE_RANGE`, `FGA`, `FGM`, `FG_PCT`.
- **Unverified:** whether the default `context_measure_simple='PTS'` omits
  missed shots ('FGA' is commonly used to include them); whether
  `GAME_EVENT_ID` matches PlayByPlayV3 `actionNumber`.

---

## Live endpoints

The live endpoints return nested JSON (use `.get_dict()`), only show the
current state of a game, and take no season or date parameters.

### ScoreBoard

- **Purpose:** today's games with status, period, clock, and score.
- **Import:** `from nba_api.live.nba.endpoints import scoreboard` ->
  `scoreboard.ScoreBoard`
- **URL path:** `scoreboard/todaysScoreboard_00.json`
- **Parameters:** none besides `proxy`, `headers`, `timeout`, `get_request`.
- **Expected output:** `{"meta": {...}, "scoreboard": {"gameDate",
  "leagueId", "leagueName", "games": [...]}}`. Each game: `gameId`,
  `gameCode`, `gameStatus`, `gameStatusText`, `period`, `gameClock`,
  `gameTimeUTC`, `gameEt`, `regulationPeriods`, `seriesGameNumber`,
  `seriesText`, `homeTeam` / `awayTeam` (`teamId`, `teamName`, `teamCity`,
  `teamTricode`, `wins`, `losses`, `score`, `inBonus`,
  `timeoutsRemaining`, `periods`), `gameLeaders`, `pbOdds`.
- **Attributes:** `.games`, `.score_board_date`.
- **Unverified:** `gameStatus` codes 1 (scheduled) and 2 (in progress);
  3 = final appears in nba_api's sample payload. When "today" rolls over.

### BoxScore

- **Purpose:** current box score of a game, with per-player statistics and
  on-court flags.
- **Import:** `from nba_api.live.nba.endpoints import boxscore` ->
  `boxscore.BoxScore`
- **URL path:** `boxscore/boxscore_{game_id}.json`
- **Parameters:** `game_id` (required).
- **Expected output:** `{"meta", "game"}`. `game` has `gameId`,
  `gameStatus`, `period`, `gameClock` (ISO duration, e.g. 'PT00M00.00S'),
  `regulationPeriods`, `arena`, `officials`, and `homeTeam` / `awayTeam`
  with team `statistics` and `players`. Each player: `status`, `order`,
  `personId`, `jerseyNum`, `position`, `starter` ('0'/'1'), `oncourt`
  ('0'/'1'), `played` ('0'/'1'), `name`, and `statistics` (`points`,
  `reboundsTotal`, `assists`, `minutes` as 'PT25M01.00S', `foulsPersonal`,
  `fieldGoalsMade`, ... `plusMinusPoints`).
- **Attributes:** `.game`, `.home_team`, `.away_team`,
  `.home_team_player_stats`, `.away_team_player_stats`,
  `.home_team_stats`, `.away_team_stats`, `.arena`, `.officials`,
  `.game_details`.
- **Unverified:** behaviour before tip-off (file may not exist).

### PlayByPlay

- **Purpose:** all actions so far in a game, with richer fields than V3.
- **Import:** `from nba_api.live.nba.endpoints import playbyplay` ->
  `playbyplay.PlayByPlay`
- **URL path:** `playbyplay/playbyplay_{game_id}.json`
- **Parameters:** `game_id` (required).
- **Expected output:** `{"meta", "game": {"gameId", "actions": [...]}}`.
  Each action includes `actionNumber` (sequential, not consecutive, per
  nba_api docs), `clock`, `timeActual`, `period`, `periodType`, `teamId`,
  `teamTricode`, `actionType`, `subType`, `descriptor`, `qualifiers`,
  `personId`, `possession`, `scoreHome`, `scoreAway`, `isFieldGoal`,
  `description`, `orderNumber`, `personIdsFilter`, and type-specific keys
  (`assistPersonId`, `foulDrawnPersonId`, `stealPersonId`,
  `blockPersonId`, `shotResult`, `shotDistance`, `x`, `y`, ...). Not every
  key appears on every action.
- **Unverified:** whether historical games are still served at this URL
  after they end (if so, it would be a richer alternative to V3).

---

## Static data (no network)

| Function | Returns |
|---|---|
| `nba_api.stats.static.teams.get_teams()` | 30 dicts: `id`, `full_name`, `abbreviation`, `nickname`, `city`, `state`, `year_founded` |
| `nba_api.stats.static.players.get_players()` | 5,198 dicts in 1.12.0: `id`, `full_name`, `first_name`, `last_name`, `is_active` |
| `teams.find_team_by_abbreviation(abbr)`, `players.find_players_by_full_name(name)` | Lookups |

The static player list is a snapshot from the nba_api release and can miss
recent signings.

## Re-verifying after an upgrade

After `pip install --upgrade nba_api`, re-run the introspection: for each
class, print `inspect.signature(cls.__init__)` and `cls.expected_data`.
Update this file and `src/schemas.py` if anything changed.
