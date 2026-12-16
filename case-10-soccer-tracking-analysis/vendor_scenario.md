# Case 10 — Vendor Scenario

## The vendor

**MeridianTrack Sports Analytics** *(fictional vendor)*

A tier-two commercial provider of optical tracking and event data for
professional and semi-professional soccer competitions.

## The offer

**Annual subscription:** **$240,000 USD** *(FICTIONAL INSTRUCTIONAL PRICING —
does not represent real market pricing)*

**What's included in the subscription:**

- Broadcast-camera-derived optical tracking at **10 Hz** for every match in
  the target competition
- Fully synchronized event data (pass / carry / shot / defensive-action /
  set-piece tags) for every match, delivered by their operations team
- Complete season coverage: approximately **380 matches per season** across
  the target competition
- Historical archive: **the prior three completed seasons** included at
  no extra charge
- Delivery: XML feed plus REST API within **~24-48 hours** after each match
- Coordinate system, entity IDs, and schema documented in a vendor spec

**What's NOT included:**

- Custom-metric development or bespoke feature engineering
- Player-of-interest event tagging beyond the standard schema
- Data engineering support for your storage / pipeline integration
- Real-time (in-match) delivery
- Individual-player consent handling — that is the club's responsibility
  for their own players

**Vendor support:** business-hours email and one dedicated Slack channel
with roughly two-day turnaround on questions. No dedicated technical
integration engineer.

## Your club's context

The Aviators (Fairfield Sports Group's soccer club) currently subscribes
to event data only (event tagging, not tracking) from a different vendor
for approximately $80,000 per year. There is no current tracking-data
subscription.

The analytics staff:

- 1 head of analytics (you or a peer)
- 2 analysts (one with SQL / Python skills, one with football-scouting background)
- Access to a shared cloud storage bucket

**Implementation constraints:**

- Your existing data pipeline does not currently ingest tracking data.
  Setting up ingestion, storage, and access patterns will require
  approximately **40-80 hours of engineering time** (someone will need
  to write the ingestion scripts, define storage conventions, and build
  reference query patterns for the analysts). This work would happen
  during the first quarter of the subscription and is not billable back
  to the vendor.
- Ongoing maintenance of the pipeline is estimated at **4-6 hours per week**
  once running.
- Analyst time to actually USE the data (define metrics, build reports,
  answer coaching questions) is on top of the engineering cost. Realistic
  ramp is **~4-6 months** before the analytics team is producing
  regularly-consumed outputs from tracking data.

## What the club expects from you

The general manager wants your Analytics team's recommendation on whether
to sign the subscription. Available options:

- **Buy the subscription** and commit to the engineering ramp
- **Pass** and stay with event-only data
- **Buy conditionally** (e.g., contingent on securing additional analyst
  headcount, or contingent on a pilot that meets a specific threshold, or
  a scaled-down version of the offer)

Your recommendation should be supported by:

1. **A proof-of-concept analysis** on the tracking sample in
   `tracking_sample.csv` and `event_sample.csv` — one specific question
   that would benefit meaningfully from tracking data, executed on the
   available sample.
2. **A cost / value framing** — the subscription price plus internal
   engineering / analyst cost, weighed against the value the tracking
   data would create for the club.
3. **A clear recommendation with defensible caveats.**

## What's fictional

MeridianTrack, the pricing, the exact hour estimates, and the Aviators'
current subscription are all fictional. The realistic elements you
should preserve in your analysis are:

- The order-of-magnitude cost (six-figure annual subscription is realistic
  for tier-two tracking providers)
- The gap between raw data availability and useful analytical output
- The under-appreciated engineering + analyst cost of adding a data source

The point of the case is to reason under uncertainty about a real
professional decision, not to guess a "correct" price.
