import os
import pandas as pd

DATA_FILE = "healthcare_data.csv"
AUDIT_REPORT_FILE = "audit_report.txt"
QUALITY_REPORT_FILE = "data_quality_report"

def load_csv_file(filename):

    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_healthcare_data.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}' successfully.")
    return dataset

def main():
    dataset = load_csv_file(DATA_FILE)
    if dataset is None:
        return

    print(dataset.shape)


main()