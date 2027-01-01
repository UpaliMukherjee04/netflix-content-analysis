import pandas as pd


def clean_data(df):
    df = df.copy()

    # Move durations that were entered in the rating column
    wrong = df["duration"].isna() & df["rating"].str.contains("min", na=False)
    df.loc[wrong, "duration"] = df.loc[wrong, "rating"]
    df.loc[wrong, "rating"] = None

    # Fill missing text values
    cols = ["director", "cast", "country", "rating"]
    df[cols] = df[cols].fillna("Unknown")

    # Convert dates
    df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), format="%B %d, %Y")
    df["year_added"] = df["date_added"].dt.year.astype("Int64")

    return df