import pandas as pd
import os

DATASET_FILE = "patients_data.csv"
CLEANED_FILE = "cleaned_patient_data.csv"
REPORT_FILE = "cleaning_report.csv"


def load_csv_file(filename):

    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_patient_data.py first.")
        return None

    patient_dataset = pd.read_csv(filename)
    print(f"'{DATASET_FILE}' file loaded successfully.")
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


def main():

    patient_dataset = load_csv_file(DATASET_FILE)

    if patient_dataset is None:
        print("File is empty")

    print(patient_dataset.shape)

    before_missing = detect_missing_values(patient_dataset, "Before cleaning")


main()