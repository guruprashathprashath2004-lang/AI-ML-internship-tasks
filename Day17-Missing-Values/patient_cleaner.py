import pandas as pd
import os
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day17-Missing-Values")
DATASET_FILE = PROJECT_DIR / "patients_data.csv"
CLEANED_FILE = PROJECT_DIR / "cleaned_patient_data.csv"
REPORT_FILE = PROJECT_DIR / "cleaning_report.txt"

NUMERIC_COLUMNS = ["Age", "Blood_Pressure", "Glucose", "BMI", "Cholesterol"]
CATEGORICAL_STRATEGY = "mode"     
MIN_VALUES = 5     


def load_csv_file(filename):

    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_patient_data.py first.")
        return None

    patient_dataset = pd.read_csv(filename)
    print(f"'{filename}' file loaded successfully.")
    return patient_dataset


def detect_missing_values(patient_dataset, title):
    
    print()
    print(f"|==== MISSING VALUES: {title} ====|\n".center(80))
    print("-" * 40)
    print(f"{"Column":<18}{"Missing":<10}{"Percentage"}")
    print("-" * 40)

    for column in patient_dataset.columns:
        count = patient_dataset[column].isnull().sum()
        percent = count / len(patient_dataset) * 100
        print(f"{column:<18}{count:<10}{percent:.1f}%") 

    print("-" * 40)

    total_missing = patient_dataset.isnull().sum().sum()
    rows_with_missing = patient_dataset.isnull().any(axis=1).sum()

    print(f"Total Missing values : {total_missing}")
    print(f"Rows with Missing Data : {rows_with_missing} of {len(patient_dataset)}")

    return total_missing


def fill_numeric(patient_dataset):
    print("\n|==== FILL NUMERIC COLUMNS (MEDIAN) ====|\n")

    for column in NUMERIC_COLUMNS:
        missing_count = patient_dataset[column].isnull().sum()
        median = patient_dataset[column].median()

        if column == "BMI":
            fill_value = round(median, 1)
        else:
            fill_value = round(median)

        patient_dataset[column] = patient_dataset[column].fillna(fill_value)

        if column != "BMI":
            patient_dataset[column] = patient_dataset[column].astype(int)    

        print(f"{column:<16}: filled {missing_count} missing values with median {fill_value}")

    return patient_dataset


def fill_categorical(patient_dataset):
    print("\n|==== FILL CATEGORICAL COLUMN (Gender) ====|\n")

    missing_count = patient_dataset["Gender"].isnull().sum()

    if CATEGORICAL_STRATEGY == "mode":
        fill_value = patient_dataset["Gender"].mode()[0]
    else:
        fill_value = "Unknown"

    patient_dataset["Gender"] = patient_dataset["Gender"].fillna(fill_value)

    print(f"Gender          : filled {missing_count} missing values with '{fill_value}' ({CATEGORICAL_STRATEGY})")
    return patient_dataset


def remove_bad_rows(patient_dataset):
    before = len(patient_dataset)
    patient_dataset = patient_dataset.dropna(thresh=MIN_VALUES)
    removed = before - len(patient_dataset)

    print("\n|==== REMOVE ROWS WITH TOO MANY MISSING VALUES ====|\n")
    print(f"Rows before : {before}")
    print(f"Rows after  : {len(patient_dataset)}")
    print(f"Rows removed: {removed}  (rows with fewer than {MIN_VALUES} values)")
    return patient_dataset, removed


def compare_before_after(before, after):
    print("\n|==== COMPARE BEFORE AND AFTER CLEANING ====|\n")
    print(f"{'Column':<18}{'Missing Before':<16}{'Missing After':<15}{'Mean Before':<14}{'Mean After'}")
    print("-" * 75)

    for column in NUMERIC_COLUMNS:
        missing_before = before[column].isnull().sum()
        missing_after = after[column].isnull().sum()
        mean_before = before[column].mean()
        mean_after = after[column].mean()
        print(f"{column:<18}{missing_before:<16}{missing_after:<15}{mean_before:<14.2f}{mean_after:.2f}")

    print(f"\nGender counts before: Male {(before['Gender'] == 'Male').sum()}, Female {(before['Gender'] == 'Female').sum()}, Missing {before['Gender'].isnull().sum()}")
    print(f"Gender counts after : Male {(after['Gender'] == 'Male').sum()}, Female {(after['Gender'] == 'Female').sum()}, Missing {after['Gender'].isnull().sum()}")
    print(f"\nRows before: {len(before)}   Rows after: {len(after)}")


def build_report(total_records, missing_before, missing_after, rows_removed):
    if missing_after == 0:
        status = "Completed (no missing values left)"
    else:
        status = "Incomplete (missing values remain)"

    report = []
    report.append("===== CLEANING REPORT =====")
    report.append(f"Total Records: {total_records}")
    report.append(f"Missing Values Before: {missing_before}")
    report.append(f"Missing Values After: {missing_after}")
    report.append(f"Rows Removed: {rows_removed}")
    report.append(f"Cleaning Status: {status}")
    return report


def save_report(report, filename):
    file = open(filename, "w", encoding="utf-8")
    for line in report:
        file.write(line + "\n")
    file.close()

    print(f"\nReport saved to {filename}")


def main():

    patient_dataset = load_csv_file(DATASET_FILE)

    if patient_dataset is None:
        return

    print(patient_dataset.shape)

    before_missing = detect_missing_values(patient_dataset, "BEFORE CLEANING")

    cleaned = patient_dataset.copy()
    cleaned, rows_removed = remove_bad_rows(cleaned)
    cleaned = fill_numeric(cleaned)
    cleaned = fill_categorical(cleaned)

    missing_after = detect_missing_values(cleaned, "AFTER CLEANING")
    compare_before_after(patient_dataset, cleaned)

    cleaned.to_csv(CLEANED_FILE, index=False)
    print(f"\nCleaned dataset saved to {CLEANED_FILE}")

    report = build_report(len(patient_dataset), before_missing, missing_after, rows_removed)
    print()
    for line in report:
        print(line)
    save_report(report, REPORT_FILE)


main()