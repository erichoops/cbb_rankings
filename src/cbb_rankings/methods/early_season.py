from cbb_rankings.sources.cjh import get_cjh_rankings
from cbb_rankings.sources.kenpom import get_kenpom_df


def generate_rankings():
    # espn_df = get_espn_sor()
    cjh_df = get_cjh_rankings()
    kenpom_df = get_kenpom_df()
    merged_df = kenpom_df.merge(cjh_df, left_on="Team", right_on="Team", how="outer")
    merged_df["Rank"] = merged_df["Rank"].fillna(365)
    merged_df["Total"] = (merged_df["Rk"] * 0.76) + (merged_df["Rank"] * 0.24)
    print(merged_df.columns)
    merged_df = merged_df.rename(
        columns={
            "Team_x": "Team",
            "Conf": "Conference",
            "Rk": "Predictive Rank",
            "Rank": "Resume Rank",
            "Total": "Score",
        }
    )
    merged_df = merged_df.sort_values(by="Score", ascending=True).reset_index(drop=True)

    merged_df.insert(0, "Rank", merged_df.index + 1)

    merged_df = merged_df[
        ["Rank", "Team", "Conference", "Predictive Rank", "Resume Rank", "Score"]
    ]

    return merged_df
