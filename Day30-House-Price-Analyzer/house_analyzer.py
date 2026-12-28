import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day30-House-Price-Analyzer")
DEFAULT_FILE = PROJECT_DIR / "house_data.csv"

 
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


def add_manual_line(ax, dataset, outliers):
    clean = dataset.drop(outliers.index)

    x1, x2 = 800, 3200
    y1 = clean.loc[(clean["AREA(sq.ft)"] - x1).abs().idxmin(), "PRICE"]
    y2 = clean.loc[(clean["AREA(sq.ft)"] - x2).abs().idxmin(), "PRICE"]
    m = (y2 - y1) / (x2 - x1)
    c = y1 - m * x1
    ax.plot([x1, x2], [m * x1 + c, m * x2 + c], color="red", linewidth=2, label="Manual line")

    # Compare: least squares line
    best_m, best_c = np.polyfit(clean["AREA(sq.ft)"], clean["PRICE"], 1)
    ax.plot([x1, x2], [best_m * x1 + best_c, best_m * x2 + best_c],
            color="green", linestyle="--", linewidth=2, label="Best-fit line")

    ax.legend()
    print("\n|==== REGRESSION LINES ====|\n")
    print(f"Manual line   : Price = {m:.1f} x Area + {c:,.0f}")
    print(f"Best-fit line : Price = {best_m:.1f} x Area + {best_c:,.0f}")
    print("Discussion: if both lines are close, the manual estimate fits the data well.")

def main():
    dataset = load_dataset(DEFAULT_FILE)
    outliers = find_outliers(dataset)
    check_relationship(dataset)
    show_report(dataset, outliers)

    fig, ax = plot_area_vs_price(dataset)
    ax.scatter(outliers["AREA(sq.ft)"], outliers["PRICE"], color="red", s=80,
               facecolors="none", linewidths=2, label="Outliers")
    add_manual_line(ax, dataset, outliers)

    fig.savefig(PROJECT_DIR / "area_vs_price.png", dpi=150, bbox_inches="tight")
    print("\nChart saved as area_vs_price.png")
    plt.show()   


main()