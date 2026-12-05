import pandas as pd
from cbb_rankings.processing.team_mapping import TORVIK_TO_KENPOM


def get_torvik():
    url = "https://barttorvik.com/2027_team_results.csv"

    df = pd.read_csv(url)

    df["team"] = df["team"].replace(TORVIK_TO_KENPOM)

    df = df[["team", "WAB", "WAB Rk"]]

    return df
