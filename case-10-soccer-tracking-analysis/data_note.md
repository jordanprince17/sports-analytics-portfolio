# Case 10 — Data Note

## Files in this folder

- `tracking_sample.csv` — 8,888 rows × 14 cols, 22 players × 404 frames at 10 Hz
- `event_sample.csv` — 24 events across 4 possessions
- `tracking_data_dictionary.md` — coordinate system, fields, join keys
- `vendor_scenario.md` — MeridianTrack subscription scenario
- `data_note.md` — this file

## Sample scope

The tracking + event sample covers a **~40-second segment** of a synthetic
match with **four possessions**:

- P001 — Team A build-up ending in a shot
- P002 — Team B goal kick to a wide shot
- P003 — Team A quick counter → goal
- P004 — Team B kickoff → turnover

The sample is deliberately small enough to work with in any tool (pandas,
R, Excel) and rich enough to illustrate multiple POC directions.

## Instructor-generated data

**INSTRUCTOR-GENERATED INSTRUCTIONAL DATA.** Neither `tracking_sample.csv`
nor `event_sample.csv` comes from a real vendor or a real match. The
data was generated for DATA 6560 course use only.

Your POC should be presented as "here is what the analysis looks like on
a sample of this shape" — not as a real-world scouting product.

## Realism disclaimers

The synthetic tracker:
- Has no occlusion gaps (real vendors often have some)
- Has minor per-frame noise but no dropped frames
- Uses formations that are clean 4-3-3s (real matches shift shape much more)
- Includes only 22 players + ball (no referees or coaching staff in the
  coordinate stream, as some real feeds have)
- Uses a single match-segment (real vendor deliveries are per-match)

The purpose is to give you enough structure to build and demonstrate an
analytical technique. The POC's transferability to a full-season vendor
delivery is part of what your Analytical Package should discuss.
