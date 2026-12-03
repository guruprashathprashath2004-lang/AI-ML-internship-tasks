import pandas as pd
import os

FILE_NAME = "customer_data.csv"

def load_csv_file(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_customers.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset


def main():
    dataset = load_csv_file(FILE_NAME)
    print(dataset.shape)


main()