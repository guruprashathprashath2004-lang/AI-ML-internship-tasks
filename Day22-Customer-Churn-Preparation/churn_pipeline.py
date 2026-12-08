import os
import numpy as np
import pandas as pd

RAW_FILE = "raw_customer_file.csv"
CLEAN_FILE = "clean_customer_data.csv"
ML_FILE = "ml_ready_customer_data.csv"

TEXT_COLUMNS = ["Gender", "City", "Contract_Type", "Payment_Method"]
NUMBER_COLUMNS = ["Age", "Tenure", "Monthly_Charges", "Total_Charges",
                  "Support_Calls", "Internet_Usage"]

HIGH_CHARGE = 100       # high monthly charges
MANY_CALLS = 5          # many support calls
HIGH_VALUE_TOTAL = 5000 # high-value customer (total charges)


def load_data(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_raw_data.py first.")
        return None
    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset


def inspect_data(dataset):
    print("\n|==== DATA INSPECTION ====|\n")
    print("Shape   :", dataset.shape)
    print("Columns :", dataset.columns.tolist())
    print("\nData types:")
    print(dataset.dtypes)

    missing = dataset.isna().sum()
    print("\nMissing values:")
    print(missing)
    print("Total missing:", missing.sum())

    print("\nDuplicate customers:", dataset.duplicated(subset=["Customer_ID"]).sum())
    print("\nStatistical summary:")
    print(dataset.describe().round(2).to_string())

    return int(missing.sum())


def remove_duplicates(dataset):
    return dataset.drop_duplicates(subset=["Customer_ID"]).copy()


def clean_text(dataset):
    dataset = dataset.copy()
    for column in TEXT_COLUMNS + ["Churn"]:
        dataset[column] = dataset[column].str.strip().str.title()   
    return dataset


def fix_invalid_values(dataset):
    dataset = dataset.copy()
    dataset["Total_Charges"] = pd.to_numeric(dataset["Total_Charges"], errors="coerce")

    dataset.loc[(dataset["Age"] < 18) | (dataset["Age"] > 100), "Age"] = np.nan
    dataset.loc[dataset["Monthly_Charges"] <= 0, "Monthly_Charges"] = np.nan
    dataset.loc[dataset["Total_Charges"] <= 0, "Total_Charges"] = np.nan
    return dataset


def fill_missing_values(dataset):
    dataset = dataset.copy()
    dataset = dataset.dropna(subset=["Churn"])                

    for column in NUMBER_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].median())

    for column in TEXT_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].mode()[0])
    return dataset


def convert_churn(dataset):
    dataset = dataset.copy()
    dataset["Churn"] = dataset["Churn"].map({"Yes": 1, "No": 0})
    return dataset


def show_filters(dataset):
    print("\n|==== FILTER ANALYSIS ====|\n")

    high_value = dataset[dataset["Total_Charges"] > HIGH_VALUE_TOTAL]
    many_calls = dataset[dataset["Support_Calls"] > MANY_CALLS]
    high_monthly = dataset[dataset["Monthly_Charges"] > HIGH_CHARGE]
    churned = dataset[dataset["Churn"] == 1]
    stayed = dataset[dataset["Churn"] == 0]

    print(f"High-value customers (total > {HIGH_VALUE_TOTAL}) : {len(high_value)}")
    print(f"Many support calls (> {MANY_CALLS})            : {len(many_calls)}")
    print(f"High monthly charges (> {HIGH_CHARGE})         : {len(high_monthly)}")
    print(f"Churned customers                        : {len(churned)}")
    print(f"Stayed customers                         : {len(stayed)}")


def show_groups(dataset):
    print("\n|==== GROUP ANALYSIS ====|\n")

    by_contract = (dataset.groupby("Contract_Type")["Churn"].mean() * 100).round(1)
    print("Churn rate % by contract type:")
    print(by_contract)

    by_city = (dataset.groupby("City")["Churn"].mean() * 100).round(1)
    print("\nChurn rate % by city:")
    print(by_city)

    # Customer type: Tenure vechu New / Loyal (un assumption)
    customer_type = np.where(dataset["Tenure"] < 12, "New", "Loyal")
    print("\nAverage monthly charges by customer type:")
    print(dataset.groupby(customer_type)["Monthly_Charges"].mean().round(2))

    print("\nAverage support calls by churn status (0 = stayed, 1 = churned):")
    print(dataset.groupby("Churn")["Support_Calls"].mean().round(2))

    return by_contract


def prepare_ml_dataset(dataset):
    X = dataset.drop(columns=["Customer_ID", "Churn"])    
    y = dataset["Churn"]                               

    X = pd.get_dummies(X, drop_first=True, dtype=int) 

    ml_ready = X.copy()
    ml_ready["Churn"] = y
    ml_ready.to_csv(ML_FILE, index=False)

    print("\n|==== ML DATASET ====|\n")
    print("X (features) shape :", X.shape)
    print("y (target) shape   :", y.shape)
    print("Saved", ML_FILE)
    return X, y


def prepare_ml_dataset(dataset):
    X = dataset.drop(columns=["Customer_ID", "Churn"])    
    y = dataset["Churn"]                                  

    X = pd.get_dummies(X, drop_first=True, dtype=int) 

    ml_ready = X.copy()
    ml_ready["Churn"] = y
    ml_ready.to_csv(ML_FILE, index=False)

    print("\n|==== ML DATASET ====|\n")
    print("X (features) shape :", X.shape)
    print("y (target) shape   :", y.shape)
    print("Saved", ML_FILE)
    return X, y

def final_report(raw, dataset, removed, missing_before, by_contract):
    print("\n" + "=" * 45)
    print("   CUSTOMER CHURN DATA PREPARATION REPORT")
    print("=" * 45)
    print(f"Total Customers         : {len(raw)}")
    print(f"Clean Customers         : {len(dataset)}")
    print(f"Removed Duplicates      : {removed}")
    print(f"Missing Values Before   : {missing_before}")
    print(f"Missing Values After    : {dataset.isna().sum().sum()}")
    print(f"Churned Customers       : {dataset['Churn'].sum()}")
    print(f"Churn Rate              : {dataset['Churn'].mean() * 100:.2f}%")
    print(f"Average Monthly Charges : {dataset['Monthly_Charges'].mean():.2f}")
    print(f"Highest Churn Segment   : {by_contract.idxmax()} ({by_contract.max()}%)")


def main():
    raw = load_data(RAW_FILE)
    if raw is None:
        return

    missing_before = inspect_data(raw)

    dataset = remove_duplicates(raw)
    removed = len(raw) - len(dataset)
    dataset = clean_text(dataset)
    dataset = fix_invalid_values(dataset)
    dataset = fill_missing_values(dataset)
    dataset = convert_churn(dataset)
    dataset.to_csv(CLEAN_FILE, index=False)

    show_filters(dataset)
    by_contract = show_groups(dataset)
    prepare_ml_dataset(dataset)
    final_report(raw, dataset, removed, missing_before, by_contract)


main()