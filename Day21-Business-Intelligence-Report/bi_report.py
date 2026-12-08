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


def regional_report(df):
    report = df.groupby("City").agg(
        Total_Revenue=("Revenue", "sum"),
        Average_Revenue=("Revenue", "mean"),
        Orders=("Order_ID", "count"),
    ).round(2)

    print("\n|==== REGIONAL REPORT (BY CITY) ====|\n")
    print(report)
    return report


def product_report(df):
    report = df.groupby("Product").agg(
        Total_Quantity=("Quantity", "sum"),
        Revenue=("Revenue", "sum"),
        Average_Order_Value=("Revenue", "mean"),
    ).round(2)

    print("\n|==== PRODUCT REPORT ====|\n")
    print(report)
    return report


def category_report(df):
    report = df.groupby("Category").agg(
        Number_of_Orders=("Order_ID", "count"),
        Revenue=("Revenue", "sum"),
        Average_Order_Value=("Revenue", "mean"),
    ).round(2)

    print("\n|==== CATEGORY REPORT ====|\n")
    print(report)
    return report


def final_summary(df, region_rep, product_rep):
    top_region = region_rep["Total_Revenue"].idxmax()
    top_product = product_rep["Revenue"].idxmax()

    print("\n" + "=" * 40)
    print("   BUSINESS INTELLIGENCE REPORT")
    print("=" * 40)
    print(f"Top Region          : {top_region}")
    print(f"Top Product         : {top_product}")
    print(f"Total Revenue       : {df['Revenue'].sum():,}")
    print(f"Average Order Value : {df['Revenue'].mean():,.2f}")


def export_reports(region_rep, product_rep, category_rep):
    region_rep.to_csv("regional_report.csv")
    product_rep.to_csv("product_report.csv")
    category_rep.to_csv("category_report.csv")
    print("\nReports saved: regional_report.csv, product_report.csv, category_report.csv")


def main():
    df = load_csv_file(DATA_FILE)
    if df is None:
        return

    region_rep = regional_report(df)
    product_rep = product_report(df)
    category_rep = category_report(df)
    final_summary(df, region_rep, product_rep)
    export_reports(region_rep, product_rep, category_rep)


if __name__ == "__main__":
    main()