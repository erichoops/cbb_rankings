# from cbb_rankings.sources.cjh import get_cjh_rankings
import pandas as pd
from cbb_rankings.sources.kenpom import get_kenpom
from cbb_rankings.sources.torvik_early import get_torvik


def normalize_score(series):
    """Normalize a higher-is-better rating to a 0–100 scale."""
    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series(50.0, index=series.index)

    return 100 * (series - minimum) / (maximum - minimum)


def generate_rankings():
    kenpom_df = get_kenpom()
    torvik_df = get_torvik()
    merged_df = kenpom_df.merge(torvik_df, left_on="Team", right_on="team", how="outer")

    # Normalize each rating to 0–100
    merged_df["Predictive Score"] = normalize_score(merged_df["NetRtg"]).round(1)

    merged_df["Resume Score"] = normalize_score(merged_df["WAB"]).round(1)

    merged_df["Total"] = (merged_df["Predictive Score"] * 0.76) + (
        merged_df["Resume Score"] * 0.24
    ).round(1)

    merged_df = merged_df.rename(
        columns={
            "Team_x": "Team",
            "Conf": "Conference",
            "Rk": "Predictive Rank",
            "WAB Rk": "Resume Rank",
            "Total": "Composite Score",
        }
    )
    merged_df = merged_df.sort_values(
        by="Composite Score", ascending=False
    ).reset_index(drop=True)

    merged_df.insert(0, "Rank", merged_df.index + 1)

    merged_df = merged_df[
        [
            "Rank",
            "Team",
            "Conference",
            "Predictive Rank",
            "Predictive Score",
            "Resume Rank",
            "Resume Score",
            "Composite Score",
        ]
    ]

    rank_columns = [
        "Rank",
        "Predictive Rank",
        "Resume Rank",
    ]

    for col in rank_columns:
        merged_df[col] = merged_df[col].round().astype("Int64")

    return merged_df
