# Case 10 — Tracking & Event Data Dictionary

## Coordinate system (both files)

**All positional data uses a single coordinate system:**

- **Origin (0, 0)** is the center of the pitch.
- **X axis** runs along the length of the pitch. Positive X is Team A's
  attacking direction (Team A attacks +x, Team B attacks −x). The pitch
  extends from x = −52.5 m (Team A's own goal) to x = +52.5 m (Team A
  target goal).
- **Y axis** runs along the width of the pitch. Positive Y is one touchline,
  negative Y the other. The pitch extends from y = −34 m to y = +34 m.
- **Units** are meters.
- **Pitch dimensions**: 105 m long × 68 m wide (standard).
- Ball and player positions never exceed the pitch bounds in the sample.

## Time system

- **Timestamps** are in seconds from the start of the match segment
  (t = 0 is the first tracked frame).
- **Frame frequency** is 10 Hz (100 ms per frame).
- **`frame_id`** is an integer starting at 0.

## `tracking_sample.csv`

Row = one player at one frame. 22 players × 404 frames ≈ 8,888 rows.

| Column | Type | Meaning |
|---|---|---|
| `match_id` | str | Match identifier. Only one match in this sample (`M001`). |
| `possession_id` | str | Possession identifier. Frames within one possession share an id (e.g., `M001_P001`). Transition/dead-ball frames carry the most recent possession id. |
| `frame_id` | int | Frame index in the segment (0, 1, 2, ...). |
| `timestamp_sec` | float | Seconds from segment start. `frame_id / 10`. |
| `team_id` | str | `TEAM_A` or `TEAM_B`. |
| `player_id` | str | Unique player identifier (e.g., `A06` = Team A, shirt 6). |
| `player_role` | str | Positional role: `GK`, `RB`, `RCB`, `LCB`, `LB`, `CDM`, `RCM`, `LCM`, `RW`, `ST`, `LW`. |
| `shirt_number` | int | Jersey number 1-11. |
| `x` | float | Player x position, meters, in the coordinate system above. |
| `y` | float | Player y position, meters. |
| `ball_x` | float | Ball x position, meters, repeated on every player row of the same frame. |
| `ball_y` | float | Ball y position, meters, repeated on every player row of the same frame. |
| `ball_possession_team` | str | Team currently in possession at this frame. |
| `event_id` | str/NA | Event identifier if this frame falls within an event window; NA otherwise. Join to `event_sample.csv` on `event_id`. |

**Missing-data conventions:**
- No missing player positions in this sample (all 22 players tracked every frame).
- `event_id` is NA when no event is active (e.g., mid-carry pauses, transitions).
- No occlusions, no vendor-side interpolation gaps. Real tracking data
  usually has some — this instructional sample does not, so you can
  focus on analysis rather than data cleaning.

## `event_sample.csv`

Row = one on-ball event. 24 events across 4 possessions.

| Column | Type | Meaning |
|---|---|---|
| `event_id` | str | Unique event identifier (`E0001`, `E0002`, ...). |
| `match_id` | str | Match identifier (`M001`). |
| `possession_id` | str | Which possession this event belongs to (join to tracking). |
| `timestamp_sec` | float | Start time of the event, seconds. |
| `frame_start`, `frame_end` | int | First and last frame in the event window. |
| `event_type` | str | One of `pass`, `carry`, `shot`, `pressure`, `recovery`, `turnover`. |
| `team_id` | str | Team that performed the event. |
| `player_id` | str | Player who performed the event (the actor). |
| `outcome` | str | Event outcome: `success`, `failure`, `on_target`, `off_target`, `goal`, `intercepted`, etc. |
| `receiver_player_id` | str/NA | Intended receiver for passes; NA for solo events (carries, shots). |
| `start_x`, `start_y` | float | Event start location. |
| `end_x`, `end_y` | float | Event end location (for passes: intended target; for shots: shot destination). |
| `duration_sec` | float | Event duration in seconds. |

## How to join tracking and events

```python
# Every event frame in tracking has the event_id populated.
# Alternatively, join by possession_id and frame window:
tracking["event_id"]  # already populated for event-window frames
# Or:
event = events[events["event_id"] == "E0006"]
window = tracking[
    (tracking["frame_id"] >= event["frame_start"].iloc[0]) &
    (tracking["frame_id"] <= event["frame_end"].iloc[0])
]
```

## Suggested analytical avenues

The data supports (among others):

- **Team width** — for a possession, average distance between the two
  widest players of the attacking team.
- **Team depth** — for a possession, distance between the deepest and
  most-advanced player of one team.
- **Defensive compactness** — average pairwise distance among the
  defensive team's outfield players.
- **Distance to nearest defender** — for the ball carrier, distance to
  the nearest opposing player. Averaged over event windows, computed
  per-role, or shown as a series over time.
- **Pressure distance** — like the above but restricted to frames within
  specified event windows.
- **Line-breaking passes** — passes whose end position is deeper into
  opposing territory than the start position, past at least N opponents.
- **Zone occupation** — divide the pitch into zones (e.g., 3 × 4 grid);
  count average frames each team occupies each zone.
- **Transition shape** — shape/spread of team positioning immediately
  after possession changes.

Pick a POC that demonstrates value both quantitatively and visually.
The case's decision is about a season-long subscription, not about
this one match; your POC should illustrate the kind of insight that
would justify (or fail to justify) that subscription cost.

## Data provenance

**INSTRUCTOR-GENERATED INSTRUCTIONAL DATA** — not sourced from any
real vendor, not a real match. Fully synthetic. Data was generated
via `build_case10.py` in the instructor's workflow (fixed random
seed, deterministic reproduction).
