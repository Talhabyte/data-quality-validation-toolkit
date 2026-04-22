from src.loader import load_csv
from src.validator import (
    check_missing_values,
    check_duplicates,
    check_invalid_emails,
    check_invalid_ages,
    calculate_quality_score,
)
from src.cleaner import clean_dataset
from src.reporter import save_report


def main():
    input_file = "data/sample_data.csv"
    cleaned_output = "output/cleaned_data.csv"
    report_output = "output/data_quality_report.json"

    print("Loading dataset...")
    df = load_csv(input_file)

    print("Running data quality checks...")
    missing_values = check_missing_values(df)
    duplicate_count = check_duplicates(df)
    invalid_email_count = check_invalid_emails(df)
    invalid_age_count = check_invalid_ages(df)
    quality_score = calculate_quality_score(df)

    print("Cleaning dataset...")
    cleaned_df = clean_dataset(df)
    cleaned_df.to_csv(cleaned_output, index=False)

    report = {
        "row_count": int(df.shape[0]),
        "column_count": int(df.shape[1]),
        "cleaned_row_count": int(cleaned_df.shape[0]),
        "missing_values": missing_values,
        "duplicate_rows": duplicate_count,
        "invalid_email_count": invalid_email_count,
        "invalid_age_count": invalid_age_count,
        "quality_score": quality_score,
    }

    save_report(report, report_output)

    print("\nValidation complete.")
    print(f"Cleaned dataset saved to: {cleaned_output}")
    print(f"Quality report saved to: {report_output}")

    print("\nQuality Summary:")
    print(report)


if __name__ == "__main__":
    main()