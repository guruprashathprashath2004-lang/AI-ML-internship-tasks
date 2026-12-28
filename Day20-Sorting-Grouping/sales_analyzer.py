import os

import pandas as pd
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


DATA_FILE = _project_directory("Day20-Sorting-Grouping") / "sales_records.csv"


def load_data(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_sales_records.py first.")
        return None

    df = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(df)} records, {len(df.columns)} columns")
    return df


def print_group_table(title, label, totals):
    print(f"\n|==== {title} ====|\n")
    print(f"{label:<16}{'Total':>16}")
    print("-" * 32)

    for name in totals.index:
        print(f"{name:<16}{totals[name]:>16,}")

    print("-" * 32)
    print(f"{'All':<16}{totals.sum():>16,}")


def show_revenue_by_region(df):
    revenue = df.groupby("Region")["Revenue"].sum()
    revenue = revenue.sort_values(ascending=False)
    print_group_table("REVENUE BY REGION", "Region", revenue)


def show_revenue_by_category(df):
    revenue = df.groupby("Category")["Revenue"].sum()
    revenue = revenue.sort_values(ascending=False)
    print_group_table("REVENUE BY CATEGORY", "Category", revenue)


def show_profit_by_salesperson(df):
    profit = df.groupby("Salesperson")["Profit"].sum()
    profit = profit.sort_values(ascending=False)
    print_group_table("PROFIT BY SALESPERSON", "Salesperson", profit)


def show_top_salesperson(df):
    revenue = df.groupby("Salesperson")["Revenue"].sum()
    profit = df.groupby("Salesperson")["Profit"].sum()

    top_revenue = revenue.idxmax()
    top_profit = profit.idxmax()

    print("\n|==== TOP SALESPERSON ====|\n")
    print(f"By revenue : {top_revenue}  (Revenue {revenue[top_revenue]:,}, Profit {profit[top_revenue]:,})")
    print(f"By profit  : {top_profit}  (Revenue {revenue[top_profit]:,}, Profit {profit[top_profit]:,})")


def show_best_region(df):
    revenue = df.groupby("Region")["Revenue"].sum()
    profit = df.groupby("Region")["Profit"].sum()

    best = revenue.idxmax()

    print("\n|==== BEST-PERFORMING REGION ====|\n")
    print(f"Region  : {best}")
    print(f"Revenue : {revenue[best]:,}")
    print(f"Profit  : {profit[best]:,}")


def show_best_category(df):
    quantity = df.groupby("Category")["Quantity"].sum()
    revenue = df.groupby("Category")["Revenue"].sum()

    best = quantity.idxmax()

    print("\n|==== BEST-SELLING CATEGORY ====|\n")
    print(f"Category   : {best}")
    print(f"Units sold : {quantity[best]:,}")
    print(f"Revenue    : {revenue[best]:,}")

    best_revenue = revenue.idxmax()
    print(f"\nHighest revenue category: {best_revenue}  ({revenue[best_revenue]:,})")


def rank_regions_by_profit(df):
    profit = df.groupby("Region")["Profit"].sum()
    profit = profit.sort_values(ascending=False)

    print("\n|==== REGIONS RANKED BY TOTAL PROFIT ====|\n")
    print(f"{'Rank':<6}{'Region':<14}{'Total Profit':>16}")
    print("-" * 36)

    rank = 1
    for region in profit.index:
        print(f"{rank:<6}{region:<14}{profit[region]:>16,}")
        rank = rank + 1


def main():
    df = load_data(DATA_FILE)
    if df is None:
        return

    show_revenue_by_region(df)
    show_revenue_by_category(df)
    show_profit_by_salesperson(df)
    show_top_salesperson(df)
    show_best_region(df)
    show_best_category(df)
    rank_regions_by_profit(df)


main()