# Case 11 — Pitcher Data Dictionary

## Files

- `subject_pitcher_history.csv` — 6-season history for the fictional composite
  subject pitcher **Marcus Steele** (age 31 heading into 2026)
- `pitcher_comparable_seasons.csv` — real MLB starter-seasons 1990-2020 with
  workload and next-season workload fields
- `pitcher_data_dictionary.md` — this file
- `data_note.md` — source, scope, and caveats

## `subject_pitcher_history.csv`

**FICTIONAL COMPOSITE. NOT A REAL PLAYER.** The workload pattern is built
from realistic historical starter profiles.

| Column | Meaning |
|---|---|
| `playerID` | Identifier for the subject (`SUBJECT001`). Not a real Lahman ID. |
| `pitcher_name` | Fictional composite name (`Marcus Steele`). |
| `fictional_composite` | Always `True` — flag confirming this is not a real player. |
| `yearID` | Season year (2020-2025). |
| `age` | Age during the season (baseball age convention). |
| `GS` | Games started. |
| `IP` | Innings pitched (as decimals, e.g., 158.1 = 158 and 1/3 innings). |
| `BFP` | Batters faced. |
| `ERA` | Earned run average. |
| `SO` | Strikeouts. |
| `BB` | Walks. |

**Subject situation:** Marcus Steele is a 31-year-old starter with a
6-season MLB history and a 218 IP most-recent season. Free-agent decision
context — how likely is he to remain a healthy, available 30+-start
starter in 2026 and beyond?

## `pitcher_comparable_seasons.csv`

Real MLB starter-seasons 1990-2020, filtered to starters (`GS >= 20`),
age 22-40. Source: Lahman database.

### Season identifiers

| Column | Meaning |
|---|---|
| `playerID` | Lahman player identifier. |
| `pitcher_name` | First + last name (best effort from Lahman `People` table). |
| `yearID` | Season year. |
| `age` | Age during the season, baseball convention (born after June 30 = age -1). |

### This-season workload

| Column | Meaning |
|---|---|
| `IP` | Innings pitched (decimal). |
| `GS` | Games started. |
| `G` | Total appearances. |
| `BFP` | Batters faced. |
| `W`, `L` | Wins, losses. |
| `SO`, `BB`, `HR` | Strikeouts, walks, home runs allowed. |
| `ERA` | Earned run average. |
| `stints` | Number of teams played for this season (1 = one team; 2 = midseason trade, etc.). |

### Prior-season workload (yearID − 1)

| Column | Meaning |
|---|---|
| `IP_prior` | Innings pitched the previous MLB season. NaN if no prior MLB season. |
| `GS_prior` | Games started previous MLB season. |
| `BFP_prior` | Batters faced previous MLB season. |

### Next-season workload (yearID + 1)

| Column | Meaning |
|---|---|
| `IP_next` | Innings pitched next season. **See handling notes below.** |
| `GS_next` | Games started next season. |
| `G_next` | Total appearances next season. |
| `BFP_next` | Batters faced next season. |
| `next_season_status` | Categorical, one of: `played_mlb`, `gap_year`, `no_mlb_return`. See below. |

### `next_season_status` values

| Value | Meaning |
|---|---|
| `played_mlb` | The pitcher had at least one MLB appearance in year t+1. `IP_next` etc. are populated with actual next-season totals. |
| `gap_year` | No MLB appearance in year t+1, but the pitcher DID appear in a later MLB season. This could be injury, minor-league demotion, or other. `IP_next` is 0. |
| `no_mlb_return` | The pitcher never appeared in an MLB game after year t. Could be retirement, career-ending injury, or out-of-sample. `IP_next` is 0. |

**Important:** Lahman alone cannot distinguish injury from retirement from
minor-league demotion. You must reason about this yourself when defining
availability outcomes.

## Defining "availability" — your choice

The dataset does NOT precompute a single availability indicator. You choose,
defend, and apply your own. Reasonable definitions include:

- **IP threshold:** availability = `IP_next >= 150`, or `>= 180`, or another
  cutoff you defend
- **Starts threshold:** availability = `GS_next >= 25` or `>= 28`
- **Combined:** availability = `IP_next >= 150 AND GS_next >= 25`
- **Category filter:** availability = `next_season_status == "played_mlb"
  AND IP_next >= 150`

Each definition produces different cohort rates. Report yours explicitly
and consider a sensitivity check across alternatives.

## Definitions of "comparable"

The dataset does NOT tell you which prior pitcher-seasons are comparable
to the subject (Marcus Steele: age 31, 218 IP recent season, 200+ IP each
of the past 3 seasons). You choose the cohort. Reasonable comparability
filters include:

- Age within ±2 of the subject (age 29-33)
- IP in the season within ±20 of subject (198-238 IP)
- Multi-year workload (subject has three consecutive 190+ IP seasons)
- Only pitchers with same or lower age
- Etc.

Different filters produce different cohort sizes and different next-season
availability rates. That is the point of the case.

## Survivorship note

The dataset filter (`GS >= 20`) itself embeds survivorship — you only see
pitchers who reached a rotation-lock workload in the target season. This
biases the comparable set toward pitchers who were healthy enough to start
20 games. When interpreting cohort rates, keep this in mind: the base rates
are for pitchers who already survived long enough to log heavy workload.

## Not-included

- Pitch types / velocity / spin-rate — Lahman doesn't have Statcast-era
  granularity. If you want to incorporate those, you're welcome to
  acquire them elsewhere and cite; the case doesn't require them.
- Medical / MRI / rehab data — not available, not appropriate to fake.
