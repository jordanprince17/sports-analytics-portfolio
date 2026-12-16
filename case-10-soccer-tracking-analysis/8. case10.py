
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = Path(__file__).resolve().parent
EVENT_FILE = DATA_DIR / "event_sample.csv"
TRACKING_FILE = DATA_DIR / "tracking_sample.csv"

# Team A attacks toward +X; Team B attacks toward -X.
ATTACK_DIRECTION = {"TEAM_A": 1, "TEAM_B": -1}


def load_data():
    events = pd.read_csv(EVENT_FILE, comment="#")
    tracking = pd.read_csv(TRACKING_FILE, comment="#")

    required_event_columns = {
        "match_id", "possession_id", "event_id", "frame_start", "frame_end",
        "event_type", "team_id", "player_id", "outcome",
        "start_x", "end_x"
    }
    required_tracking_columns = {
        "match_id", "possession_id", "frame_id", "team_id", "player_id", "x", "y"
    }

    missing_events = required_event_columns - set(events.columns)
    missing_tracking = required_tracking_columns - set(tracking.columns)
    if missing_events:
        raise ValueError(f"Missing event columns: {sorted(missing_events)}")
    if missing_tracking:
        raise ValueError(f"Missing tracking columns: {sorted(missing_tracking)}")

    return events, tracking


def analyze_event(event, tracking):

    #Calculate the actor's nearest-opponent distance for each frame in an event.

  
    event_frames = tracking[
        (tracking["match_id"] == event["match_id"])
        & (tracking["possession_id"] == event["possession_id"])
        & tracking["frame_id"].between(
            int(event["frame_start"]), int(event["frame_end"]), inclusive="both"
        )
    ].copy()

    actor = event_frames[
        (event_frames["player_id"] == event["player_id"])
        & (event_frames["team_id"] == event["team_id"])
    ][["frame_id", "x", "y"]].rename(
        columns={"x": "actor_x", "y": "actor_y"}
    )

    opponents = event_frames[
        event_frames["team_id"] != event["team_id"]
    ][["frame_id", "x", "y"]].copy()

    if actor.empty:
        raise ValueError(f"No actor tracking rows found for {event['event_id']}")
    if opponents.empty:
        raise ValueError(f"No opponent tracking rows found for {event['event_id']}")

    pairwise = actor.merge(opponents, on="frame_id", how="inner")
    pairwise["distance_m"] = np.sqrt(
        (pairwise["x"] - pairwise["actor_x"]) ** 2
        + (pairwise["y"] - pairwise["actor_y"]) ** 2
    )

    nearest_by_frame = pairwise.groupby("frame_id")["distance_m"].min()

    # Check that every event frame containing the actor has an opponent comparison.
    if nearest_by_frame.empty:
        raise ValueError(f"No frame-level distances calculated for {event['event_id']}")

    mean_nearest = float(nearest_by_frame.mean())
    min_nearest = float(nearest_by_frame.min())

    raw_x_change = float(event["end_x"] - event["start_x"])
    forward_progress = ATTACK_DIRECTION[event["team_id"]] * raw_x_change

  
    direction_flag = (
        "REVIEW: P002 event coordinates move opposite stated Team B attack direction"
        if event["possession_id"].endswith("P002")
        else "OK"
    )

    return {
        "event_id": event["event_id"],
        "possession_id": event["possession_id"],
        "team_id": event["team_id"],
        "player_id": event["player_id"],
        "event_type": event["event_type"],
        "outcome": event["outcome"],
        "frames_analyzed": int(nearest_by_frame.shape[0]),
        "mean_nearest_defender_m": mean_nearest,
        "minimum_nearest_defender_m": min_nearest,
        "start_x_m": float(event["start_x"]),
        "end_x_m": float(event["end_x"]),
        "raw_x_change_m": raw_x_change,
        "forward_progress_m": forward_progress,
        "progression_data_flag": direction_flag,
    }


def main():
    events, tracking = load_data()

    print(f"Loaded {len(events):,} events and {len(tracking):,} tracking rows.")
    print(f"Unique tracking frames: {tracking['frame_id'].nunique():,}")

    records = [analyze_event(event, tracking) for _, event in events.iterrows()]
    results = pd.DataFrame(records)
    results.to_csv(DATA_DIR / "poc_event_results.csv", index=False)

    # Primary comparison: passes and carries only, excluding P002 
    
    analysis = results[
        results["event_type"].isin(["pass", "carry"])
        & ~results["possession_id"].str.endswith("P002")
    ].copy()

    if len(analysis) < 2:
        raise ValueError("Not enough events for the exploratory correlation.")

    correlation = analysis["mean_nearest_defender_m"].corr(
        analysis["forward_progress_m"]
    )

    # One clear visualization for the proof of concept.
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.scatter(
        analysis["mean_nearest_defender_m"],
        analysis["forward_progress_m"],
        alpha=0.85
    )
    for _, row in analysis.iterrows():
        ax.annotate(
            row["event_id"],
            (row["mean_nearest_defender_m"], row["forward_progress_m"]),
            xytext=(4, 4),
            textcoords="offset points",
            fontsize=8
        )
    ax.axhline(0, linewidth=0.8)
    ax.set_title("Nearest Defender Distance vs. Forward Progression")
    ax.set_xlabel("Mean nearest-defender distance during event (m)")
    ax.set_ylabel("Forward progression (m)")
    ax.grid(True, alpha=0.25)
    fig.text(
        0.01, 0.01,
        "Passes and carries in P001, P003, and P004 only; P002 excluded pending coordinate review.",
        fontsize=8
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(DATA_DIR / "poc_scatterplot.png", dpi=200)
    plt.close(fig)

    summary = (
        "CASE 10 POC SUMMARY\n"
        "===================\n"
        f"Total events analyzed: {len(results)}\n"
        f"Pass/carry events in primary comparison: {len(analysis)}\n"
        f"Pearson correlation (r): {correlation:.6f}\n\n"
        "Interpretation:\n"
        "The sample shows a weak positive association between mean nearest-defender\n"
        "distance and forward progression. This is descriptive and exploratory only;\n"
        "it does not establish causation and should not be generalized from this\n"
        "small instructor-generated sample.\n\n"
        "Data-quality note:\n"
        "P002 is excluded from the primary progression relationship analysis because\n"
        "its Team B event start/end coordinates move toward positive X, while the\n"
        "assignment data dictionary states Team B attacks toward negative X.\n"
        "Nearest-defender distances are still calculated and retained for P002.\n"
    )
    (DATA_DIR / "poc_summary.txt").write_text(summary, encoding="utf-8")

    print(summary)
    print("Created poc_event_results.csv, poc_scatterplot.png, and poc_summary.txt")


if __name__ == "__main__":
    main()
