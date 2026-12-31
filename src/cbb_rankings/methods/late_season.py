import pandas as pd
import requests as req


def generate_rankings():
    # Download 2027 Bart Torvik team sheets
    torvik_download = "https://barttorvik.com/2027_teamsheets.json"

    # Define headers as a dictionary
    custom_headers = {
        "User-Agent": "gh-approved",
        "Accept": "application/json",
    }

    resp = req.get(torvik_download, headers=custom_headers, timeout=30)
    resp.raise_for_status()

    data = resp.json()
    df = pd.DataFrame(data[0])

    # Assign column names
    df.columns = [
        "team",
        "NET",
        "KPI",
        "SOR",
        "resume_metric_avg",
        "BPI",
        "KP",
        "TRK",
        "predictive_metric_avg",
        "WAB",
    ]

    # Convert averages to numeric
    df["resume_metric_avg"] = pd.to_numeric(df["resume_metric_avg"], errors="coerce")

    df["predictive_metric_avg"] = pd.to_numeric(
        df["predictive_metric_avg"], errors="coerce"
    )

    # Round averages
    df["resume_metric_avg"] = df["resume_metric_avg"].round(1)
    df["predictive_metric_avg"] = df["predictive_metric_avg"].round(1)

    # Clean team names
    df["team"] = df["team"].astype(str).str.replace(r"\d+", "", regex=True).str.strip()

    # Remove rows with missing averages
    df = df.dropna(subset=["resume_metric_avg", "predictive_metric_avg"])

    # Weights
    resume_weight = 0.45
    predictive_weight = 1 - resume_weight

    # Calculate weighted composite score
    df["combined_avg"] = (
        df["resume_metric_avg"] * resume_weight
        + df["predictive_metric_avg"] * predictive_weight
    ).round(1)

    # Convert selected columns to integers
    int_columns = ["NET", "WAB", "KPI", "SOR", "BPI", "KP", "TRK"]
    df[int_columns] = df[int_columns].astype(int)

    # Sort by combined_avg, lowest score first
    # df = df.sort_values(
    #     by="combined_avg",
    #     ascending=True
    # )

    # Calculate weighted selection metric average
    df["Eric_Hoops_Score"] = (
        df["SOR"] * 0.2 + df["WAB"] * 0.19 + df["KP"] * 0.61
    ).round(2)

    # Calculate rank: lowest combined_avg gets rank 1
    df["rank"] = df["Eric_Hoops_Score"].rank(ascending=True, method="first").astype(int)

    # Sort by Eric_Hoops_Score, lowest score first
    df = df.sort_values(by="rank", ascending=True)

    # Assign groups of 4, up to Group 14
    df["Projected Tournament Seed"] = ((df["rank"] - 1) // 4 + 1).where(
        df["rank"] <= 56
    )

    # Set rank as index (starts at 1; remove rank column)
    df = df.set_index("rank", drop=False)

    # Arrange final columns in requested order
    df = df[
        [
            "rank",
            "team",
            "Projected Tournament Seed",
            "Eric_Hoops_Score",
            "NET",
            "KPI",
            "SOR",
            "WAB",
            "resume_metric_avg",
            "BPI",
            "KP",
            "TRK",
            "predictive_metric_avg",
            # "combined_avg",
        ]
    ]

    return df
