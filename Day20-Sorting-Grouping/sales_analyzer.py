import os

import pandas as pd

DATA_FILE = "sales_records.csv"


def load_data(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_sales_records.py first.")
        return None

    df = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(df)} records, {len(df.columns)} columns")
    return df


def main():
    df = load_data(DATA_FILE)
    if df is None:
        return

    print(df.head(3).to_string())


main()