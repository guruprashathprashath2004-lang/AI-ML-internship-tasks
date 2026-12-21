import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

RAW_FILE = "raw_customer_file.csv"
TARGET = "Churn"
ID_COLUMN = "Customer_ID"
TEXT_COLUMNS = ["Gender", "City", "Contract_Type", "Payment_Method"]
NUMBER_COLUMNS = ["Age", "Tenure", "Monthly_Charges", "Total_Charges",
                  "Support_Calls", "Internet_Usage"]


def load_dataset(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Copy it from the Day 22 folder.")
        return None
    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset


def main():
    raw = load_dataset(RAW_FILE)
    if raw is None:
        return
    print(raw.head())


main()