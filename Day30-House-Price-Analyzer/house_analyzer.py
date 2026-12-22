import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DEFAULT_FILE = "house_data.csv"

def load_dataset(filename):

    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_sales_records.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} records, {len(dataset.columns)} columns")
    return dataset

def main():
    dataset = load_dataset(DEFAULT_FILE)
    print(dataset.head().to_string())

main()