import re
import pandas as pd


EMAIL_PATTERN = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def check_missing_values(df: pd.DataFrame) -> dict:
    return df.isnull().sum().to_dict()


def check_duplicates(df: pd.DataFrame) -> int:
    return int(df.duplicated().sum())


def check_invalid_emails(df: pd.DataFrame, column: str = "email") -> int:
    invalid_count = 0

    for value in df[column].dropna():
        if not re.match(EMAIL_PATTERN, str(value)):
            invalid_count += 1

    return invalid_count


def check_invalid_ages(df: pd.DataFrame, column: str = "age") -> int:
    invalid_count = 0

    for value in df[column].dropna():
        try:
            age = float(value)
            if age < 0 or age > 120:
                invalid_count += 1
        except ValueError:
            invalid_count += 1

    return invalid_count


def calculate_quality_score(df: pd.DataFrame) -> float:
    total_cells = df.shape[0] * df.shape[1]
    missing_cells = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    penalty = missing_cells + duplicate_rows
    score = max(0, ((total_cells - penalty) / total_cells) * 100)

    return round(score, 2)