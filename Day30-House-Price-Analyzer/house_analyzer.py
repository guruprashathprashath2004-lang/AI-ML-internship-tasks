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

def main():
    dataset = load_dataset(DEFAULT_FILE)

    fig, ax = plot_area_vs_price(dataset)
    plt.show()

    outliers = find_outliers(dataset)
    check_relationship(dataset)

main()