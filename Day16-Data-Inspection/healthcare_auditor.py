import os
import pandas as pd

DATA_FILE = "healthcare_data.csv"
AUDIT_REPORT_FILE = "audit_report.txt"
QUALITY_REPORT_FILE = "data_quality_report"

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

def main():
    dataset = load_csv_file(DATA_FILE)
    if dataset is None:
        return

    print(dataset.shape)
    show_shape_and_types(dataset)

    missing_total = check_missing_values(dataset)
    duplicate_count = check_duplicates(dataset)
    problems = find_invalid(dataset)
    invalid_total = check_invalid_records(dataset, problems)


main()