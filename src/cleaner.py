import pandas as pd


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates()


def fill_missing_country(df: pd.DataFrame) -> pd.DataFrame:
    if "country" in df.columns:
        df["country"] = df["country"].fillna("Unknown")
    return df


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    df = remove_duplicates(df)
    df = fill_missing_country(df)
    return df