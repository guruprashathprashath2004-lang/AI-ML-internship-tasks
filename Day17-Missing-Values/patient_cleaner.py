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

def main():

    patient_dataset = load_csv_file(DATASET_FILE)

    if patient_dataset is None:
        print("File is empty")

    print(patient_dataset.shape)

main()