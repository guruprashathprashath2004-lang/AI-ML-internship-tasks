import os
import pandas as pd
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day16-Data-Inspection")
DATA_FILE = PROJECT_DIR / "healthcare_data.csv"
AUDIT_REPORT_FILE = PROJECT_DIR / "audit_report.txt"
QUALITY_REPORT_FILE = PROJECT_DIR / "data_quality_report.txt"

VALID_AGE_MIN = 0
VALID_AGE_MAX = 120
NUMBER_COLUMNS = ["Age", "Blood_Pressure", "Glucose", "Weight"]

def load_csv_file(filename):

    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_healthcare_data.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}' successfully.")
    return dataset


def show_shape_and_types(dataset):
    print("\n|==== DATASET SHAPE AND DATA TYPES ====|\n")
    print(f"Shape   : {dataset.shape}  (rows, columns)")
    print(f"Rows    : {len(dataset)}")
    print(f"Columns : {len(dataset.columns)}")

    print("\nData types:")
    print(dataset.dtypes)

    print("\nFirst 5 records:")
    print(dataset.head(5).to_string())


def check_missing_values(dataset):
    print("\n|==== MISSING VALUES ====|\n")

    missing_per_column = dataset.isnull().sum()
    total_missing = missing_per_column.sum()

    for column in dataset.columns:
        count = missing_per_column[column]
        percent = count / len(dataset) * 100
        print(f"{column:<20}: {count}  ({percent:.1f}%)")

    print(f"\nTotal missing values: {total_missing}")
    return total_missing


def check_duplicates(dataset):
    print("\n|==== DUPLICATE RECORDS ====|\n")

    full_duplicates = dataset.duplicated().sum()
    duplicate_patients = dataset.duplicated(subset=["Patient_ID"]).sum()

    print(f"Duplicate rows (all columns same) : {full_duplicates}")
    print(f"Duplicate patients (same Patient_ID): {duplicate_patients}")

    if duplicate_patients > 0:
        repeated = dataset[dataset.duplicated(subset=["Patient_ID"], keep=False)]
        repeated = repeated.sort_values("Patient_ID")
        print("\nRepeated patients:")
        print(repeated.to_string())

    return duplicate_patients


def find_invalid(dataset):
    problems = {}

    # 1. Incorrect age values
    age_number = pd.to_numeric(dataset["Age"], errors="coerce")
    problems["invalid_age"] = (age_number < VALID_AGE_MIN) | (age_number > VALID_AGE_MAX)

    # 2. Text in number columns (wrong data type)
    for column in NUMBER_COLUMNS:
        converted = pd.to_numeric(dataset[column], errors="coerce")
        problems["text_in_" + column] = converted.isnull() & dataset[column].notnull()

    # 3. Invalid dates
    dates = pd.to_datetime(dataset["Appointment_Date"], errors="coerce")
    problems["invalid_date"] = dates.isnull() & dataset["Appointment_Date"].notnull()

    return problems


def get_invalid_rows(problems):
    invalid_rows = problems["invalid_age"].copy()

    for name in problems:
        invalid_rows = invalid_rows | problems[name]

    return invalid_rows


def check_invalid_records(dataset, problems):
    print("\n|==== INVALID RECORDS ====|\n")

    print(f"Incorrect age (below {VALID_AGE_MIN} or above {VALID_AGE_MAX}): {problems['invalid_age'].sum()}")
    print(dataset[problems["invalid_age"]].to_string())

    print("\nWrong data types (text in number columns):")
    for column in NUMBER_COLUMNS:
        mask = problems["text_in_" + column]
        print(f"  {column:<16}: {mask.sum()}  {dataset.loc[mask, column].tolist()}")

    mask = problems["invalid_date"]
    print(f"\nInvalid appointment dates: {mask.sum()}  {dataset.loc[mask, 'Appointment_Date'].tolist()}")

    invalid_rows = get_invalid_rows(problems)
    print(f"\nTotal invalid records (rows with at least one invalid value): {invalid_rows.sum()}")
    return invalid_rows.sum()


def build_audit_report(dataset, missing_total, duplicate_count, problems, invalid_total):
    report = []

    report.append("===== HEALTHCARE DATASET AUDIT REPORT =====")
    report.append(f"Dataset shape : {dataset.shape[0]} rows x {dataset.shape[1]} columns")

    report.append("")
    report.append("Data types:")
    for column in dataset.columns:
        report.append(f"  {column:<20}{dataset[column].dtype}")

    report.append("")
    report.append("Missing values:")
    for column in dataset.columns:
        report.append(f"  {column:<20}{dataset[column].isnull().sum()}")
    report.append(f"  Total missing : {missing_total}")

    report.append("")
    report.append(f"Duplicate patients (same Patient_ID): {duplicate_count}")

    report.append("")
    report.append("Invalid records:")
    report.append(f"  Incorrect age values        : {problems['invalid_age'].sum()}")
    for column in NUMBER_COLUMNS:
        report.append(f"  Text in {column:<16}: {problems['text_in_' + column].sum()}")
    report.append(f"  Invalid appointment dates   : {problems['invalid_date'].sum()}")
    report.append(f"  Rows with invalid values    : {invalid_total}")

    return report


def save_report(report, filename):
    file = open(filename, "w", encoding="utf-8")
    for line in report:
        file.write(line + "\n")
    file.close()

    print(f"\nReport saved to {filename}")


def build_quality_report(dataset, duplicate_count, problems):
    total_rows = len(dataset)
    total_cells = dataset.shape[0] * dataset.shape[1]

    missing_cells = dataset.isnull().sum().sum()
    rows_with_missing = dataset.isnull().any(axis=1)         
    duplicate_rows = dataset.duplicated(subset=["Patient_ID"])
    invalid_rows = get_invalid_rows(problems)

    problem_rows = rows_with_missing | duplicate_rows | invalid_rows
    problem_count = problem_rows.sum()
    clean_count = total_rows - problem_count
    quality_score = clean_count / total_rows * 100

    if quality_score >= 90:
        rating = "Good"
    elif quality_score >= 75:
        rating = "Fair"
    else:
        rating = "Poor"

    report = []
    report.append("===== DATA QUALITY REPORT =====")
    report.append(f"Total records             : {total_rows}")
    report.append(f"Total cells               : {total_cells}")
    report.append(f"Missing cells             : {missing_cells}  ({missing_cells / total_cells * 100:.2f}% of cells)")
    report.append(f"Rows with missing values  : {rows_with_missing.sum()}  ({rows_with_missing.sum() / total_rows * 100:.1f}%)")
    report.append(f"Duplicate patients        : {duplicate_count}  ({duplicate_count / total_rows * 100:.1f}%)")
    report.append(f"Rows with invalid values  : {invalid_rows.sum()}  ({invalid_rows.sum() / total_rows * 100:.1f}%)")
    report.append(f"Rows with any problem     : {problem_count}")
    report.append(f"Clean records             : {clean_count}")
    report.append(f"Data quality score        : {quality_score:.1f}%")
    report.append(f"Data quality rating       : {rating}")

    return report

def main():
    dataset = load_csv_file(DATA_FILE)
    if dataset is None:
        return

    show_shape_and_types(dataset)
    missing_total = check_missing_values(dataset)
    duplicate_count = check_duplicates(dataset)

    problems = find_invalid(dataset)
    invalid_total = check_invalid_records(dataset, problems)

    audit_report = build_audit_report(dataset, missing_total, duplicate_count, problems, invalid_total)
    print()
    for line in audit_report:
        print(line)
    save_report(audit_report, AUDIT_REPORT_FILE)

    quality_report = build_quality_report(dataset, duplicate_count, problems)
    print()
    for line in quality_report:
        print(line)
    save_report(quality_report, QUALITY_REPORT_FILE)


main()