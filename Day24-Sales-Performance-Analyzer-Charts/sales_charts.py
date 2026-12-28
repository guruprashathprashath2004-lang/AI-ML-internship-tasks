import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day24-Sales-Performance-Analyzer-Charts")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
CATEGORIES = ["Electronics", "Fashion", "Groceries", "Home"]
HEADER = ["MONTH", "REVENUE", "ORDERS", "PROFIT", "PRODUCT_CATEGORY"]


def create_dataset():

    datas = []

    np.random.seed(42)

    for month in MONTHS:
        for category in CATEGORIES:
            revenue = int(np.random.randint(50000, 300001))
            orders = int(np.random.randint(100, 501))
            profit = revenue * np.round(np.random.uniform(0.10, 0.30), 2)

            datas.append([month, revenue, orders, profit, category])

    return pd.DataFrame(datas, columns=HEADER)


def monthly_total(dataset):

    total = dataset.groupby("MONTH")[["REVENUE", "ORDERS", "PROFIT"]].sum().reindex(MONTHS)

    return total


def plot_revenue_trend(dataset):

    monthly = monthly_total(dataset)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly.index, monthly["REVENUE"], marker="o", color="red", label="Revenue")
    ax.set_title("Monthly Revenue Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()

    return fig


def plot_revenue_by_category(dataset):

    by_category = dataset.groupby("PRODUCT_CATEGORY")["REVENUE"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(by_category.index, by_category.values, color="steelblue", label="Revenue")
    ax.bar_label(bars, fmt="%.0f")
    ax.set_title("Revenue by Category")
    ax.set_xlabel("Product Category")
    ax.set_ylabel("Revenue")
    ax.legend()
    fig.tight_layout()

    return fig


def plot_orders_by_category(dataset):

    orders = dataset.groupby("PRODUCT_CATEGORY")["ORDERS"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(orders.values, labels=orders.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Orders by Category")
    ax.legend(orders.index, title="Category", loc="upper right")
    fig.tight_layout()

    return fig


def dataset_analysis(dataset):

    monthly = monthly_total(dataset)

    high_rev_month = monthly["REVENUE"].idxmax()
    low_rev_month = monthly["REVENUE"].idxmin()
    most_prof_category = dataset.groupby("PRODUCT_CATEGORY")["PROFIT"].sum()
    category_with_high_order = dataset.groupby("PRODUCT_CATEGORY")["ORDERS"].sum()

    print("|==== ANALYSIS ====|\n".center(60))
    print(f"Highest Revenue Month    : {high_rev_month}")
    print(f"Lowest Revenue Month     : {low_rev_month}")
    print(f"Most Profitable Category : {most_prof_category.idxmax()} ({most_prof_category.max():,.2f})")
    print(f"Highest order category   : {category_with_high_order.idxmax()} ({category_with_high_order.max():,} orders)")


def comparison(dataset):

    monthly = monthly_total(dataset)
    x = np.arange(1, 13)
    width = 0.35

    fig, ax = plt.subplots(figsize = (11, 5))
    ax.bar(x - width / 2, monthly["REVENUE"], width, color="steelblue", label="Revenue")
    ax.bar(x + width / 2, monthly["PROFIT"], width, color="orange", label="Profit")
    ax.set_title("Revenue vs Profit by Month")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.legend()
    fig.tight_layout()
    return fig


def main():

    dataset = create_dataset()
    dataset_analysis(dataset)

    figures = {
        "revenue_trend.png" : plot_revenue_trend(dataset),
        "revenue_by_category.png" : plot_revenue_by_category(dataset),
        "order_by_category.png" : plot_orders_by_category(dataset),
        "revenue_vs_profit.png" : comparison(dataset)
    }

    for filename, fig in figures.items():
        fig.savefig(PROJECT_DIR / filename, dpi=150)
    print("\nCharts saved as PNG files.")

    plt.show()


main()