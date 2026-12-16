# Week 8 Play-by-Play Data Dictionary

**File:** `Week8_fourth_down_pbp.csv`

Four seasons of NFL play-by-play (2022 through 2025 regular season + playoffs),
filtered to offensive plays with valid expected-points and win-probability
fields. This gives you enough data to compute your own aggregations —
league-wide fourth-down conversion rates by distance, field-goal make rates
by distance, punt net field position by starting field position, and state
value estimates.

**Note on scale:** the file has hundreds of thousands of plays across four
seasons. Load it with `pandas.read_csv()` skipping the header comment
(`comment="#"`) and filter aggressively before analysis.

## Identification

| Column | Meaning |
|---|---|
| `season` | NFL season year (2022, 2023, 2024, or 2025). Season year = year the season started. |
| `game_id` | nflverse game identifier (e.g., `2024_20_BAL_BUF`) |
| `play_id` | play sequence identifier within the game |
| `week` | NFL week (regular season 1-18; playoffs 19-22) |
| `game_date` | ISO date the game was played |
| `home_team`, `away_team` | team abbreviations |

## Situation (pre-snap state)

| Column | Meaning |
|---|---|
| `posteam` | team with possession |
| `defteam` | team on defense |
| `qtr` | 1-4 regulation; 5 = overtime |
| `time` | scoreboard clock (`MM:SS`) |
| `game_seconds_remaining` | seconds left in the entire game (regulation) |
| `quarter_seconds_remaining` | seconds left in current quarter |
| `down` | 1st, 2nd, 3rd, or 4th |
| `ydstogo` | yards to gain for a 1st down |
| `yardline_100` | **distance in yards from the offense's endzone (0-100)**. `yardline_100 = 5` means the offense is 5 yards from the endzone (goal-line). `yardline_100 = 60` means the offense is at their own 40. This is the standard field-position column. |
| `posteam_type` | `home` or `away` for the offense |
| `posteam_timeouts_remaining` | timeouts left for the offense |
| `defteam_timeouts_remaining` | timeouts left for the defense |

## Score state (pre-snap)

| Column | Meaning |
|---|---|
| `posteam_score` | offense's current score |
| `defteam_score` | defense's current score |
| `score_differential` | posteam_score − defteam_score (positive = offense leads) |

## Play type

| Column | Meaning |
|---|---|
| `play_type` | `run`, `pass`, `field_goal`, `punt`, `kickoff`, `extra_point`, `qb_kneel`, `qb_spike`. For 4th-down analysis: `run` or `pass` means "go for it"; `field_goal` means FG attempt; `punt` means punt. |
| `desc` | free-text play description |
| `yards_gained` | net yards on the play (for runs/passes) |
| `pass_attempt`, `rush_attempt`, `sack` | 1/0 indicators (a sack counts as a pass attempt but not a rush attempt) |

## Fourth-down outcome

| Column | Meaning |
|---|---|
| `fourth_down_converted` | 1 if the offense went for it on 4th down and gained enough yards for a 1st down |
| `fourth_down_failed` | 1 if the offense went for it on 4th down and did not gain enough |

Note: these fields are populated on 4th-down `run`/`pass` plays. For 4th-down
plays where the offense punts or kicks a FG, both fields are 0.

## Field goal

| Column | Meaning |
|---|---|
| `field_goal_attempt` | 1 if FG attempt |
| `field_goal_result` | `made`, `missed`, `blocked`, or NA |
| `kick_distance` | FG distance in yards |

## Punt

| Column | Meaning |
|---|---|
| `punt_attempt` | 1 if punt |
| `punt_downed` | 1 if the punt was downed by the punting team |
| `punt_out_of_bounds` | 1 if the punt went out of bounds |
| `touchback` | 1 if the play resulted in a touchback (punt or kick into the endzone) |
| `return_yards` | return yards on kickoffs/punts |

To compute NET punt outcome you'll typically want the yard line where the
receiving team ends up. The easiest path: for each punt play, look at the
NEXT play in the same game (by `play_id`) — its `yardline_100` (with
appropriate flip since possession changes) is where the receiving team
started their drive. That's the net field position outcome.

## Scoring / turnovers

| Column | Meaning |
|---|---|
| `touchdown` | 1 if TD on this play |
| `safety` | 1 if safety scored |
| `return_touchdown` | 1 if the play resulted in a defensive/return TD |
| `interception` | 1 if pass intercepted |
| `fumble`, `fumble_lost` | 1 if fumble occurred / possession changed on the fumble |

## Analytics (nflfastR modeled)

| Column | Meaning |
|---|---|
| `ep` | expected points for the current offense from the pre-snap state |
| `epa` | expected-points added on the play (post minus pre) |
| `wp` | pre-snap win probability for the offense (0 to 1) |
| `wpa` | win-probability added on the play (post minus pre) |

These are model outputs from nflfastR. They are not oracle truths; they
carry model uncertainty on the order of 2-3 percentage points for `wp`.

## Suggested analytical strategy

Standard workflow for building a decision chart:

1. **Estimate 4th-down conversion rates by distance.**
   Filter to 4th-down `run`/`pass` plays. Group by `ydstogo` (or binned
   distance) and compute `mean(fourth_down_converted)`. Watch sample
   sizes for uncommon distances.

2. **Estimate FG make rates by distance.**
   Filter to `field_goal_attempt == 1`. Group by `kick_distance` (or binned).
   Compute `mean(field_goal_result == 'made')`.

3. **Estimate punt net outcomes by starting field position.**
   Filter to `punt_attempt == 1`. Compute net field position from the next
   play's `yardline_100` (with appropriate handling of possession flip).
   Group by starting `yardline_100`.

4. **Compute state values (WP or EP).**
   For each pre-snap state (down, distance, field position, score/time),
   use average `wp` or `ep` from the data as the state value. Watch cells
   that are sparse.

5. **Build the branch EV comparison.**
   For each `(ydstogo, yardline_100)` combination, compute:
   - E[value | GO] = P(convert) × V(convert state) + (1 − P(convert)) × V(fail state)
   - E[value | FG] = P(make) × V(after made FG) + P(miss) × V(after missed FG)
   - E[value | PUNT] = V(net punt position, opponent's ball)
   Choose max.

6. **Derive the decision rule and design the chart.**

The key judgment calls: distance binning (bin size), field-position binning,
which objective (WP vs. EP), handling of low-sample cells, and how much
smoothing to apply. Defend your choices in the memo.
