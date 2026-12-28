import os
from datetime import datetime

import pandas as pd
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day18-Data-Cleaning")
RAW_FILE = PROJECT_DIR / "raw_orders.csv"
CLEAN_FILE = PROJECT_DIR / "clean_orders.csv"
LOG_FILE = PROJECT_DIR / "cleaning_log.txt"

# Date formats (05/01/2026 = 5 January, DD/MM/YYYY)
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d %b %Y"]


def load_data(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_raw_orders.py first.")
        return None

    df = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(df)} rows, {len(df.columns)} columns")
    return df


def fix_column_names(df, log):
    new_names = []
    changes = []

    for name in df.columns:
        new_name = name.strip().replace(" ", "_")
        new_names.append(new_name)
        if new_name != name:
            changes.append(f"{name} -> {new_name}")

    df.columns = new_names

    message = f"Fixed column names: {len(changes)} names changed ({', '.join(changes)})"
    print(message)
    log.append(message)
    return df


def remove_duplicates(df, log):
    before = len(df)
    df = df.drop_duplicates()
    df = df.reset_index(drop=True)
    removed = before - len(df)

    message = f"Removed {removed} duplicate orders ({before} -> {len(df)} rows)"
    print(message)
    log.append(message)
    return df


def standardize_city(df, log):
    old_cities = df["City"].copy()
    df["City"] = df["City"].str.strip().str.title()
    changed = (old_cities != df["City"]).sum()

    message = f"Standardized City names (strip spaces + proper case): {changed} values changed, {df['City'].nunique()} cities now {sorted(df['City'].unique().tolist())}"
    print(message)
    log.append(message)
    return df


def remove_invalid_quantity(df, log):
    before = len(df)
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

    df = df[df["Quantity"] > 0]            # sariyaana quantity mattum (NaN-um poidum)
    df = df.reset_index(drop=True)
    df["Quantity"] = df["Quantity"].astype(int)
    removed = before - len(df)

    message = f"Removed {removed} orders with invalid quantity (0, negative or not a number) ({before} -> {len(df)} rows)"
    print(message)
    log.append(message)
    return df


def fill_missing_price(df, log):
    missing_before = df["Price"].isnull().sum()

    for product in df["Product"].unique():
        mask = df["Product"] == product
        median_price = df.loc[mask, "Price"].median()
        df.loc[mask & df["Price"].isnull(), "Price"] = median_price

    missing_after = df["Price"].isnull().sum()

    message = f"Filled {missing_before - missing_after} missing prices using the median price of the same product (missing now: {missing_after})"
    print(message)
    log.append(message)
    return df


def fix_date(text):
    if pd.isnull(text):
        return None

    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), date_format).strftime("%Y-%m-%d")
        except ValueError:
            pass

    return None


def fix_dates(df, log):
    old_dates = df["Order_Date"].tolist()
    fixed_dates = []
    changed = 0

    for text in old_dates:
        fixed = fix_date(text)
        fixed_dates.append(fixed)
        if fixed != text:
            changed = changed + 1

    df["Order_Date"] = pd.to_datetime(fixed_dates, errors="coerce")

    before = len(df)
    df = df.dropna(subset=["Order_Date"])
    df = df.reset_index(drop=True)
    removed = before - len(df)

    message = f"Converted Order_Date to YYYY-MM-DD: {changed} dates reformatted, {removed} invalid dates removed"
    print(message)
    log.append(message)
    return df


def add_calculated_columns(df, log):
    df["Total"] = df["Quantity"] * df["Price"]
    df["Order_Month"] = df["Order_Date"].dt.month
    df["Order_Year"] = df["Order_Date"].dt.year

    message = "Added calculated columns: Total (Quantity x Price), Order_Month, Order_Year"
    print(message)
    log.append(message)
    return df


def save_log(log, filename):
    file = open(filename, "w", encoding="utf-8")

    file.write("===== CLEANING LOG =====\n")
    step = 1
    for line in log:
        file.write(f"Step {step}: {line}\n")
        step = step + 1

    file.close()
    print(f"\nCleaning log saved to {filename}")


def main():
    log = []

    df = load_data(RAW_FILE)
    if df is None:
        return

    raw_rows = len(df)

    print("\n|==== CLEANING STEPS ====|\n")
    df = fix_column_names(df, log)
    df = remove_duplicates(df, log)
    df = standardize_city(df, log)
    df = remove_invalid_quantity(df, log)
    df = fill_missing_price(df, log)
    df = fix_dates(df, log)
    df = add_calculated_columns(df, log)

    df.to_csv(CLEAN_FILE, index=False)
    message = f"Saved {CLEAN_FILE}: {len(df)} rows, {len(df.columns)} columns"
    print(message)
    log.append(message)

    print("\n|==== FINAL CHECK ====|\n")
    print(f"Rows: {raw_rows} (raw) -> {len(df)} (clean)")
    print(f"Missing values left : {df.isnull().sum().sum()}")
    print(f"Duplicate rows left : {df.duplicated().sum()}")
    print(f"Invalid quantities  : {(df['Quantity'] <= 0).sum()}")
    print("\nData types:")
    print(df.dtypes)
    print("\nFirst 5 rows:")
    print(df.head(5).to_string())

    save_log(log, LOG_FILE)


main()