import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day25-Customer-Behavior-Analyzer")

np.random.seed(42)

CUSTOMER_COUNT = 1000
HEADER = ["AGE", "INCOME", "PURCHASE_AMOUNT", "WEBSITE_VISIT", "TIME_SPENT", "CUNSTOMER_RATING"]

def create_dataset():
    datas = []

    for i in range(CUSTOMER_COUNT):
        age = np.random.randint(18, 60)
        income = np.random.randint(20000, 150001)
        website_visit = np.random.randint(1, 31)
        purchase_amount = (income * 0.25) + (website_visit * 250)
        time_spent = np.round((website_visit * 2) + np.random.uniform(5, 30), 1)
        customer_rating = np.round(np.random.uniform(1, 5), 1)
        
        datas.append([age, income, purchase_amount, website_visit, time_spent, customer_rating])

    dataset =  pd.DataFrame(datas, columns=HEADER)

    outlier_rows = np.random.choice(CUSTOMER_COUNT, 9, replace=False)
    dataset.loc[outlier_rows, ["PURCHASE_AMOUNT"]] *= 3

    return dataset


def plot_scatter(dataset, x_lab, y_lab, title):

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(dataset[x_lab], dataset[y_lab], s=10, alpha=0.5, color="red", label="Customers")
    ax.set_title(title)
    ax.set_xlabel(x_lab)
    ax.set_ylabel(y_lab)
    ax.grid(True)
    ax.legend()
    fig.tight_layout()

    return fig


def plot_histogram(dataset, column, bins, title):

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(dataset[column], bins=bins, color="steelblue", label=column)
    ax.axvline(dataset[column].mean(), color="red", linestyle="--", label="Mean")
    ax.axvline(dataset[column].median(), color="green", linestyle="--", label="Median")
    ax.set_title(title)
    ax.set_xlabel(column)
    ax.set_ylabel("Number of Customers")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()

    return fig


def find_outliers(dataset, column):
    q1 = dataset[column].quantile(0.25)
    q3 = dataset[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = dataset[(dataset[column] < lower) | (dataset[column] > upper)]

    print(f"\n|==== OUTLIERS: {column} ====|\n")
    print(f"Normal range : {lower:,.2f} to {upper:,.2f}")
    print(f"Outliers found: {len(outliers)}")
    print(outliers.sort_values(column, ascending=False).head(10).to_string())
    return outliers


def show_distribution(dataset):
    print("\n|==== DATA DISTRIBUTION ====|\n")
    for column in dataset.columns:
        mean = dataset[column].mean()
        median = dataset[column].median()

        if mean > median * 1.05:
            shape = "right skewed"
        elif mean < median * 0.95:
            shape = "left skewed"
        else:
            shape = "roughly symmetric"

        print(f"{column:<16} mean {mean:>10,.2f}  median {median:>10,.2f}  -> {shape}")


def highest_spending_group(dataset):
    data = dataset.copy()
    data["Age_Group"] = pd.cut(data["AGE"], bins=[17, 30, 45, 60, 100],
                               labels=["18-30", "31-45", "46-60", "60+"])
    data["Income_Group"] = pd.cut(data["INCOME"], bins=[0, 60000, 120000, 200000],
                                  labels=["Low", "Medium", "High"])

    by_age = data.groupby("Age_Group", observed=True)["PURCHASE_AMOUNT"].mean()
    by_income = data.groupby("Income_Group", observed=True)["PURCHASE_AMOUNT"].mean()

    print("\n|==== HIGHEST-SPENDING GROUP ====|\n")
    print("Average purchase by age group:")
    print(by_age.round(2))
    print(f"-> Highest: {by_age.idxmax()}")
    print("\nAverage purchase by income group:")
    print(by_income.round(2))
    print(f"-> Highest: {by_income.idxmax()}")


def show_correlation(dataset):
    corr = dataset.corr()

    print("\n|==== CORRELATION ====|\n")
    print(corr.round(2))

    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.columns)))
    ax.set_yticklabels(corr.columns)
    for i in range(len(corr.columns)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
    ax.set_title("Correlation Heatmap")
    fig.colorbar(image)
    fig.tight_layout()
    return fig


def describe_strength(value):
    strength = abs(value)
    if strength >= 0.7:
        level = "Strong"
    elif strength >= 0.3:
        level = "Moderate"
    else:
        level = "Weak / no relationship"

    if value > 0:
        direction = "positive"
    elif value < 0:
        direction = "negative"
    else:
        direction = "none"

    return level, direction


def identify_relationships(dataset):
    print("\n|==== POSSIBLE RELATIONSHIPS ====|\n")

    pairs = [
        ("INCOME", "PURCHASE_AMOUNT"),
        ("WEBSITE_VISIT", "PURCHASE_AMOUNT"),
        ("AGE", "PURCHASE_AMOUNT"),
        ("WEBSITE_VISIT", "TIME_SPENT"),
        ("CUNSTOMER_RATING", "PURCHASE_AMOUNT"),
    ]

    for first, second in pairs:
        value = dataset[first].corr(dataset[second])
        level, direction = describe_strength(value)
        print(f"{first:<16} vs {second:<16}: {value:>6.2f}  -> {level} ({direction})")


def main():

    dataset = create_dataset()
    find_outliers(dataset, "PURCHASE_AMOUNT")
    show_distribution(dataset)
    identify_relationships(dataset)
    highest_spending_group(dataset)

    figures = {
        "income_vs_purchase.png" : plot_scatter(dataset, "INCOME", "PURCHASE_AMOUNT", "Income vs Purchase Amount"),
        "age_histogram.png"      : plot_histogram(dataset, "AGE", 15, "Customer Age Distribution"),
        "purchase_histogram.png" : plot_histogram(dataset, "PURCHASE_AMOUNT", 15, "Purchase Amount Distribution"),
        "visits_vs_purchase"     : plot_scatter(dataset, "WEBSITE_VISIT", "PURCHASE_AMOUNT", "Website Visits vs Purchase Amount"),
        "correlation_heatmap.png": show_correlation(dataset),
    }

    for filename, fig in figures.items():
        fig.savefig(PROJECT_DIR / filename, dpi=150)
    print("Charts saved as PNG files.")

    plt.show()


main()

