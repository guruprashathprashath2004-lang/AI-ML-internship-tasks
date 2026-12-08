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
    df = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(df)} rows, {len(df.columns)} columns")
    return df


def inspect_data(df):
    print("\n|==== DATA INSPECTION ====|\n")
    print("Shape   :", df.shape)
    print("Columns :", df.columns.tolist())
    print("\nData types:")
    print(df.dtypes)

    missing = df.isna().sum()
    print("\nMissing values:")
    print(missing)
    print("Total missing:", missing.sum())

    print("\nDuplicate customers:", df.duplicated(subset=["Customer_ID"]).sum())
    print("\nStatistical summary:")
    print(df.describe().round(2).to_string())

    return int(missing.sum())


def remove_duplicates(df):
    return df.drop_duplicates(subset=["Customer_ID"]).copy()


def clean_text(df):
    df = df.copy()
    for column in TEXT_COLUMNS + ["Churn"]:
        df[column] = df[column].str.strip().str.title()   
    return df


def fix_invalid_values(df):
    df = df.copy()
    df["Total_Charges"] = pd.to_numeric(df["Total_Charges"], errors="coerce")

    df.loc[(df["Age"] < 18) | (df["Age"] > 100), "Age"] = np.nan
    df.loc[df["Monthly_Charges"] <= 0, "Monthly_Charges"] = np.nan
    df.loc[df["Total_Charges"] <= 0, "Total_Charges"] = np.nan
    return df


def fill_missing_values(df):
    df = df.copy()
    df = df.dropna(subset=["Churn"])                

    for column in NUMBER_COLUMNS:
        df[column] = df[column].fillna(df[column].median())

    for column in TEXT_COLUMNS:
        df[column] = df[column].fillna(df[column].mode()[0])
    return df


def convert_churn(df):
    df = df.copy()
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    return df


def show_filters(df):
    print("\n|==== FILTER ANALYSIS ====|\n")

    high_value = df[df["Total_Charges"] > HIGH_VALUE_TOTAL]
    many_calls = df[df["Support_Calls"] > MANY_CALLS]
    high_monthly = df[df["Monthly_Charges"] > HIGH_CHARGE]
    churned = df[df["Churn"] == 1]
    stayed = df[df["Churn"] == 0]

    print(f"High-value customers (total > {HIGH_VALUE_TOTAL}) : {len(high_value)}")
    print(f"Many support calls (> {MANY_CALLS})            : {len(many_calls)}")
    print(f"High monthly charges (> {HIGH_CHARGE})         : {len(high_monthly)}")
    print(f"Churned customers                        : {len(churned)}")
    print(f"Stayed customers                         : {len(stayed)}")


def show_groups(df):
    print("\n|==== GROUP ANALYSIS ====|\n")

    by_contract = (df.groupby("Contract_Type")["Churn"].mean() * 100).round(1)
    print("Churn rate % by contract type:")
    print(by_contract)

    by_city = (df.groupby("City")["Churn"].mean() * 100).round(1)
    print("\nChurn rate % by city:")
    print(by_city)

    # Customer type: Tenure vechu New / Loyal (un assumption)
    customer_type = np.where(df["Tenure"] < 12, "New", "Loyal")
    print("\nAverage monthly charges by customer type:")
    print(df.groupby(customer_type)["Monthly_Charges"].mean().round(2))

    print("\nAverage support calls by churn status (0 = stayed, 1 = churned):")
    print(df.groupby("Churn")["Support_Calls"].mean().round(2))

    return by_contract


def main():
    raw = load_data(RAW_FILE)
    if raw is None:
        return

    inspect_data(raw)

    df = remove_duplicates(raw)
    df = clean_text(df)
    df = fix_invalid_values(df)
    df = fill_missing_values(df)
    df = convert_churn(df)

    df.to_csv(CLEAN_FILE, index=False)
    print(f"\nSaved {CLEAN_FILE}: {df.shape}")
    print("Missing values after cleaning:", df.isna().sum().sum())

    show_filters(df)
    by_contract = show_groups(df)
    

main()