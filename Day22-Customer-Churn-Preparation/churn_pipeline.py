import os
import numpy as np
import pandas as pd
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day22-Customer-Churn-Preparation")
RAW_FILE = PROJECT_DIR / "raw_customer_file.csv"
CLEAN_FILE = PROJECT_DIR / "clean_customer_data.csv"
ML_FILE = PROJECT_DIR / "ml_ready_customer_data.csv"

TEXT_COLUMNS = ["Gender", "City", "Contract_Type", "Payment_Method"]
NUMBER_COLUMNS = ["Age", "Tenure", "Monthly_Charges", "Total_Charges", "Support_Calls", "Internet_Usage"]

HIGH_CHARGE = 100
MANY_CALLS = 5
HIGH_VALUE_TOTAL = 5000


def load_data(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_raw_data.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset


def inspect_data(dataset):
    print("\n|==== DATA INSPECTION ====|\n")
    print("Shape:", dataset.shape)
    print("Columns:", dataset.columns.tolist())

    print("\nData types:")
    print(dataset.dtypes)

    missing = dataset.isna().sum()
    print("\nMissing values:")
    print(missing)
    print("Total missing:", int(missing.sum()))

    if "Customer_ID" in dataset.columns:
        duplicates = dataset.duplicated(subset=["Customer_ID"]).sum()
    else:
        duplicates = dataset.duplicated().sum()

    print("\nDuplicate records:", int(duplicates))
    print("\nStatistical summary:")
    print(dataset.describe(include="all").transpose())

    return int(missing.sum())


def remove_duplicates(dataset):
    if "Customer_ID" in dataset.columns:
        return dataset.drop_duplicates(subset=["Customer_ID"]).copy()

    return dataset.drop_duplicates().copy()


def clean_text(dataset):
    dataset = dataset.copy()

    for column in TEXT_COLUMNS + ["Churn"]:
        if column in dataset.columns:
            dataset[column] = dataset[column].astype("string").str.strip().str.title()

    return dataset


def fix_invalid_values(dataset):
    dataset = dataset.copy()

    for column in NUMBER_COLUMNS:
        if column in dataset.columns:
            dataset[column] = pd.to_numeric(dataset[column], errors="coerce")

    dataset.loc[(dataset["Age"] < 18) | (dataset["Age"] > 100), "Age"] = np.nan
    dataset.loc[dataset["Monthly_Charges"] <= 0, "Monthly_Charges"] = np.nan
    dataset.loc[dataset["Total_Charges"] < 0, "Total_Charges"] = np.nan
    dataset.loc[dataset["Tenure"] < 0, "Tenure"] = np.nan
    dataset.loc[dataset["Support_Calls"] < 0, "Support_Calls"] = np.nan
    dataset.loc[dataset["Internet_Usage"] < 0, "Internet_Usage"] = np.nan

    return dataset


def fill_missing_values(dataset):
    dataset = dataset.copy()
    dataset = dataset.dropna(subset=["Churn"]).copy()

    for column in NUMBER_COLUMNS:
        if column in dataset.columns:
            median_value = dataset[column].median()

            if pd.isna(median_value):
                median_value = 0

            dataset[column] = dataset[column].fillna(median_value)

    for column in TEXT_COLUMNS:
        if column in dataset.columns:
            modes = dataset[column].mode()

            if modes.empty:
                fill_value = "Unknown"
            else:
                fill_value = modes.iloc[0]

            dataset[column] = dataset[column].fillna(fill_value)

    return dataset


def convert_churn(dataset):
    dataset = dataset.copy()
    dataset["Churn"] = dataset["Churn"].astype("string").str.strip().str.title()
    dataset["Churn"] = dataset["Churn"].replace({"Y": "Yes", "N": "No", "True": "Yes", "False": "No"})
    dataset["Churn"] = dataset["Churn"].map({"Yes": 1, "No": 0})
    dataset = dataset.dropna(subset=["Churn"]).copy()
    dataset["Churn"] = dataset["Churn"].astype(int)

    return dataset


def show_filters(dataset):
    print("\n|==== FILTER ANALYSIS ====|\n")

    high_value = dataset[dataset["Total_Charges"] > HIGH_VALUE_TOTAL]
    many_calls = dataset[dataset["Support_Calls"] > MANY_CALLS]
    high_monthly = dataset[dataset["Monthly_Charges"] > HIGH_CHARGE]
    churned = dataset[dataset["Churn"] == 1]
    stayed = dataset[dataset["Churn"] == 0]

    print(f"High-value customers (total charges > {HIGH_VALUE_TOTAL}): {len(high_value)}")
    print(f"Many support calls (> {MANY_CALLS}): {len(many_calls)}")
    print(f"High monthly charges (> {HIGH_CHARGE}): {len(high_monthly)}")
    print(f"Churned customers: {len(churned)}")
    print(f"Stayed customers: {len(stayed)}")


def show_groups(dataset):
    print("\n|==== GROUP ANALYSIS ====|\n")

    by_contract = (dataset.groupby("Contract_Type")["Churn"].mean() * 100).round(2).sort_values(ascending=False)
    print("Churn rate % by contract type:")
    print(by_contract)

    by_city = (dataset.groupby("City")["Churn"].mean() * 100).round(2).sort_values(ascending=False)
    print("\nChurn rate % by city:")
    print(by_city)

    customer_type = np.where(dataset["Tenure"] < 12, "New", "Loyal")
    average_charges = dataset.groupby(customer_type)["Monthly_Charges"].mean().round(2)
    print("\nAverage monthly charges by customer type:")
    print(average_charges)

    average_calls = dataset.groupby("Churn")["Support_Calls"].mean().round(2)
    print("\nAverage support calls by churn status (0=stayed, 1=churned):")
    print(average_calls)

    return by_contract


def prepare_ml_dataset(dataset):
    columns_to_remove = ["Churn"]

    if "Customer_ID" in dataset.columns:
        columns_to_remove.append("Customer_ID")

    X = dataset.drop(columns=columns_to_remove).copy()
    y = dataset["Churn"].copy()

    X = pd.get_dummies(X, drop_first=True, dtype=int)

    ml_ready = X.copy()
    ml_ready["Churn"] = y.to_numpy()
    ml_ready.to_csv(ML_FILE, index=False)

    print("\n|==== ML DATASET ====|\n")
    print("X (features) shape:", X.shape)
    print("y (target) shape:", y.shape)
    print("Saved", ML_FILE)

    return X, y


def final_report(raw_dataset, clean_dataset, removed, missing_before, by_contract):
    churned_count = int(clean_dataset["Churn"].sum())
    churn_rate = clean_dataset["Churn"].mean() * 100

    print("\n" + "=" * 45)
    print("   CUSTOMER CHURN DATA PREPARATION REPORT")
    print("=" * 45)
    print(f"Total Customers: {len(raw_dataset)}")
    print(f"Clean Customers: {len(clean_dataset)}")
    print(f"Removed Duplicates: {removed}")
    print(f"Missing Values Before: {missing_before}")
    print(f"Missing Values After: {int(clean_dataset.isna().sum().sum())}")
    print(f"Churned Customers: {churned_count}")
    print(f"Churn Rate: {churn_rate:.2f}%")
    print(f"Average Monthly Charges: {clean_dataset['Monthly_Charges'].mean():.2f}")

    if not by_contract.empty:
        print(f"Highest Churn Segment: {by_contract.idxmax()} ({by_contract.max():.2f}%)")


def main():
    raw_dataset = load_data(RAW_FILE)

    if raw_dataset is None:
        return

    missing_before = inspect_data(raw_dataset)

    dataset = remove_duplicates(raw_dataset)
    removed = len(raw_dataset) - len(dataset)

    dataset = clean_text(dataset)
    dataset = fix_invalid_values(dataset)
    dataset = fill_missing_values(dataset)
    dataset = convert_churn(dataset)

    dataset.to_csv(CLEAN_FILE, index=False)
    print(f"\nClean dataset saved to {CLEAN_FILE}")

    show_filters(dataset)
    by_contract = show_groups(dataset)
    prepare_ml_dataset(dataset)
    final_report(raw_dataset, dataset, removed, missing_before, by_contract)


if __name__ == "__main__":
    main()