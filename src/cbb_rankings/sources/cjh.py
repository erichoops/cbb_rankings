import requests
import pandas as pd
from cbb_rankings.processing.team_mapping import CJH_TO_KENPOM


def get_cjh_rankings():
    url = "https://cjhanalytics.com/live_ratings_2027.json"

    data = requests.get(url).json()

    rows = []

    for team, stats in data["teams"].items():
        live_rq = stats.get("live_rq")
        bmq = stats.get("live_bmq")

        if live_rq is None or bmq is None:
            continue

        rows.append(
            {
                "Team": team,
                "LIVE RQ": live_rq,
                "BMQ": bmq,
                "Combined": (live_rq * 0.5) + (bmq * 0.5),
            }
        )

    df = pd.DataFrame(rows)

    df["Team"] = df["Team"].replace(CJH_TO_KENPOM)

    df = df.sort_values("Combined", ascending=False).reset_index(drop=True)

    # Add ranking index starting at 1
    df.insert(0, "Rank", df.index + 1)

    return df
