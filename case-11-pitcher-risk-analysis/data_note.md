# Case 11 — Data Note

## Files

- `subject_pitcher_history.csv` — 6-season history for the fictional composite
  subject **Marcus Steele** (age 31, most recent season 218 IP over 33 starts)
- `pitcher_comparable_seasons.csv` — real MLB starter-seasons 1990-2020 with
  season, prior-year, and next-year workload fields for cohort analysis
- `pitcher_data_dictionary.md` — field-by-field explanation and cohort
  definition guidance
- `data_note.md` — this file

## Subject pitcher is fictional

**Marcus Steele is not a real MLB pitcher.** His workload history is a
composite built from realistic patterns. This is deliberate:

1. Using a real active pitcher for a "will he stay available" analysis
   would step near medical inference on an identifiable individual —
   not appropriate for a classroom exercise.
2. A composite is reusable year-over-year without going stale.
3. The workload profile (200+ IP for three consecutive years, age 31) is
   common enough that plenty of real comparables exist.

You are not being asked to predict Marcus Steele's health. You are being
asked to write a professional risk brief that a front office would use to
inform a free-agent contract decision — using cohort evidence from
comparable historical pitchers, with clear articulation of what the data
can and cannot say.

## Source

- **Comparable pitchers file:** Lahman database Pitching + People tables,
  loaded from [`cdalzell/Lahman`](https://github.com/cdalzell/Lahman) on
  GitHub, access date 2026-08-25.
- **Subject pitcher:** instructor-generated composite, `SUBJECT001`
  identifier, `fictional_composite = True` flag preserved throughout.

## Scope

- **1990-2020** MLB starter-seasons
- **GS >= 20** in the target season (rotation-lock workload)
- **Age 22-40** in the target season
- Result: several thousand rows, plenty for cohort analysis at multiple
  slice-definitions

## What NOT to do

- Do not present cohort rates as a prediction for Marcus Steele's health.
  Cohort rates are base rates for comparable pitchers — the brief should
  frame them as such.
- Do not build a black-box model. The value of the brief is in the
  transparency of the cohort definition and the honesty about limits.
- Do not conflate "pitched next season" with "healthy next season" — the
  data cannot distinguish injury from retirement from demotion. The brief
  should acknowledge this explicitly.
