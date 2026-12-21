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


def understand_dataset(dataset):
    print("\n|==== PART 1: DATASET UNDERSTANDING ====|\n")
    print(f"Rows       : {dataset.shape[0]}")
    print(f"Columns    : {dataset.shape[1]}")
    print("\nData types:")
    print(dataset.dtypes)

    missing = dataset.isna().sum()
    print("\nMissing values:")
    print(missing[missing > 0])
    print("Total missing:", missing.sum())

    duplicates = dataset.duplicated(subset=[ID_COLUMN]).sum()
    print("\nDuplicate records (same Customer_ID):", duplicates)

    print("\nNumerical columns :", dataset.select_dtypes("number").columns.tolist())
    print("Categorical columns:", dataset.select_dtypes(exclude="number").columns.tolist())
    return int(missing.sum()), int(duplicates)


def clean_dataset(raw):
    dataset = raw.drop_duplicates(subset=[ID_COLUMN]).copy()

    for column in TEXT_COLUMNS + [TARGET]:
        dataset[column] = dataset[column].str.strip().str.title()

    dataset["Total_Charges"] = pd.to_numeric(dataset["Total_Charges"], errors="coerce")
    dataset.loc[(dataset["Age"] < 18) | (dataset["Age"] > 100), "Age"] = np.nan
    dataset.loc[dataset["Monthly_Charges"] <= 0, "Monthly_Charges"] = np.nan
    dataset.loc[dataset["Total_Charges"] <= 0, "Total_Charges"] = np.nan

    dataset = dataset.dropna(subset=[TARGET])
    for column in NUMBER_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].median())
    for column in TEXT_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].mode()[0])

    dataset["Churn_Number"] = dataset[TARGET].map({"Yes": 1, "No": 0})
    return dataset


def main():
    raw = load_dataset(RAW_FILE)
    if raw is None:
        return
    missing_before, duplicates_before = understand_dataset(raw)
    dataset = clean_dataset(raw)
    print(f"\nAfter cleaning: {dataset.shape}, missing = {dataset.isna().sum().sum()}")


main()