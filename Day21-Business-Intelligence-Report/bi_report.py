import os
import pandas as pd

DATA_FILE = "sales_data.csv"


def load_csv_file(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found.")
        return None

    df = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(df)} rows, {len(df.columns)} columns")
    return df


def main():
    df = load_csv_file(DATA_FILE)
    if df is None:
        return
    print(df.head())


main()