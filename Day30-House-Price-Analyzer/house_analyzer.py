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


def plot_area_vs_price(dataset):
    fig, ax = plt.subplots(figsize = (9, 6))
    ax.scatter(dataset["AREA(sq.ft)"], dataset["PRICE"], s=25, alpha=0.7, color="steelblue", label="Houses")
    ax.set_title("AREA vs PRICE", fontweight="bold")
    ax.set_xlabel("Area (sq.ft)")
    ax.set_ylabel("Price")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    return fig, ax


def find_outliers(dataset):
    
    ratio = dataset["PRICE"] / dataset["AREA(sq.ft)"]
    q1 = ratio.quantile(0.25)
    q3 = ratio.quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 - 1.5 * iqr

    outliers = dataset[(ratio < lower) | (ratio > upper)]
    print()
    print("|==== POSSIBLE OUTLIERS ====|\n".center(50))
    print(f"Normal price for sq.ft range : {lower:,.1f} to {upper:,.1f}")
    print(f"Outliers found : {len(outliers)}\n")
    print(outliers.to_string(index=False))
    return outliers


def check_relationship(dataset):
    print()
    print("|==== RELATIONSHIP CHECK ====|\n".center(50))
    for column in ["AREA(sq.ft)", "BEDROOMS", "BATHROOMS", "AGE"]:
        value = dataset[column].corr(dataset["PRICE"])
        print(f"{column} vs Price : {value:>6.2f}")


def show_report(dataset, outliers):
    clean = dataset.drop(outliers.index)
    corr_all = dataset["AREA(sq.ft)"].corr(dataset["PRICE"])
    corr_clean = clean["AREA(sq.ft)"].corr(clean["PRICE"])

    print("\n" + "=" * 50)
    print("   HOUSE PRICE RELATIONSHIP REPORT")
    print("=" * 50)
    print("Feature  : Area (sq.ft)")
    print("Target   : Price")
    print(f"Relationship : Positive (correlation {corr_all:.2f} with outliers, {corr_clean:.2f} without)")
    print(f"Possible Outliers : House IDs {outliers['HOUSE_ID'].tolist()}")
    suitable = "Yes" if corr_clean >= 0.7 else "Not sure"
    print(f"Is Linear Regression Suitable? {suitable}")
    print("Reason: Points follow a straight upward trend, a few outliers are far from the line.")

    print("\nTerms:")
    print("Feature               : input column used to predict (Area)")
    print("Target                : value we want to predict (Price)")
    print("Positive relationship : when X increases, Y increases (Area and Price)")
    print("Negative relationship : when X increases, Y decreases (Age and Price)")
    print("Outlier               : a point far away from the general pattern")


def main():
    dataset = load_dataset(DEFAULT_FILE)

    fig, ax = plot_area_vs_price(dataset)
    plt.show()

    outliers = find_outliers(dataset)
    check_relationship(dataset)

    show_report(dataset, outliers)

main()