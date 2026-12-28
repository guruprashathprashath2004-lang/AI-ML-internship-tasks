import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day28-ECommerce-EDA-System")

NUM_TRANSACTIONS = 5000
CITIES = ["Colombo", "Kandy", "Galle", "Jaffna", "Kurunegala"]

# Product: [Category, minimum price, maximum price]
PRODUCTS = {
    "Laptop": ["Electronics", 90000, 250000],
    "Smartphone": ["Electronics", 40000, 180000],
    "Headphones": ["Electronics", 3000, 25000],
    "T-Shirt": ["Fashion", 1500, 5000],
    "Jeans": ["Fashion", 3000, 9000],
    "Rice 5kg": ["Groceries", 1200, 1800],
    "Tea Packet": ["Groceries", 500, 900],
    "Sofa": ["Home", 40000, 120000],
    "Lamp": ["Home", 2000, 9000],
    "Notebook": ["Stationery", 200, 600],
    "Backpack": ["Stationery", 3000, 8000],
}


def create_dataset():
    np.random.seed(42)  
    n = NUM_TRANSACTIONS

    product_names = list(PRODUCTS.keys())
    products = np.random.choice(product_names, n)
    categories = [PRODUCTS[p][0] for p in products]
    price = np.array([np.random.randint(PRODUCTS[p][1], PRODUCTS[p][2] + 1) for p in products])

    quantity = np.random.randint(1, 8, n)
    discount = np.random.choice([0, 5, 10, 15, 20, 25], n)
    revenue = np.round(price * quantity * (1 - discount / 100), 2)

    rating = np.clip(3.2 + discount * 0.03 + np.random.normal(0, 0.6, n), 1, 5).round(1)

    outlier_rows = np.random.choice(n, 10, replace=False)
    quantity[outlier_rows] = quantity[outlier_rows] * 12
    revenue = np.round(price * quantity * (1 - discount / 100), 2)

    return pd.DataFrame({
        "Customer_Age": np.random.randint(18, 71, n),
        "Gender": np.random.choice(["Male", "Female"], n),
        "Product": products,
        "Category": categories,
        "Price": price,
        "Quantity": quantity,
        "Revenue": revenue,
        "Discount": discount,
        "Rating": rating,
        "City": np.random.choice(CITIES, n),
    })


def plot_revenue_distribution(ax, dataset):
    sns.histplot(data=dataset, x="Revenue", bins=40, kde=True, color="steelblue", ax=ax)
    ax.set_title("Revenue Distribution", fontweight="bold")
    ax.set_xlabel("Revenue")
    ax.set_ylabel("Number of Transactions")


def plot_age_distribution(ax, dataset):
    sns.histplot(data=dataset, x="Customer_Age", bins=20, kde=True, color="seagreen", ax=ax)
    ax.set_title("Customer Age Distribution", fontweight="bold")
    ax.set_xlabel("Customer Age")
    ax.set_ylabel("Number of Customers")


def plot_category_comparison(ax, dataset):
    by_category = dataset.groupby("Category")["Revenue"].sum().reset_index()
    by_category = by_category.sort_values("Revenue", ascending=False)
    sns.barplot(data=by_category, x="Category", y="Revenue", hue="Category",
                legend=False, ax=ax)
    ax.set_title("Total Revenue by Category", fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Revenue")


def plot_category_count(ax, dataset):
    order = dataset["Category"].value_counts().index
    sns.countplot(data=dataset, x="Category", order=order, hue="Category",
                  legend=False, ax=ax)
    ax.set_title("Transactions per Category", fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Number of Transactions")


def plot_price_vs_rating(ax, dataset):
    sns.scatterplot(data=dataset, x="Price", y="Rating", alpha=0.3, s=15, ax=ax)
    ax.set_title("Price vs Rating", fontweight="bold")
    ax.set_xlabel("Price")
    ax.set_ylabel("Rating")


def plot_revenue_boxplot(ax, dataset):
    sns.boxplot(data=dataset, x="Category", y="Revenue", hue="Category",
                legend=False, ax=ax)
    ax.set_title("Revenue by Category (Box Plot)", fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Revenue")


def build_dashboard(dataset):
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    plot_revenue_distribution(axes[0][0], dataset)
    plot_category_comparison(axes[0][1], dataset)
    plot_price_vs_rating(axes[0][2], dataset)
    plot_revenue_boxplot(axes[1][0], dataset)
    plot_age_distribution(axes[1][1], dataset)
    plot_category_count(axes[1][2], dataset)

    for ax in axes.flatten():
        ax.tick_params(axis="x", rotation=30)

    fig.suptitle("E-Commerce EDA Dashboard", fontsize=16, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    return fig


def plot_correlation(dataset):
    corr = dataset.select_dtypes("number").corr()

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Numerical Feature Correlation Heatmap", fontweight="bold")
    fig.tight_layout()
    return fig


def plot_pairplot(dataset):
    columns = ["Price", "Quantity", "Revenue", "Rating"]
    sample = dataset.sample(500, random_state=42)        # 5000 rows slow, so 500

    grid = sns.pairplot(sample[columns], plot_kws={"alpha": 0.4, "s": 15})
    grid.figure.suptitle("Pair Plot of Selected Features", y=1.02)
    return grid.figure


def show_insights(dataset):
    print("\n|==== EDA INSIGHTS ====|\n")

    # Distribution
    mean = dataset["Revenue"].mean()
    median = dataset["Revenue"].median()
    shape = "right skewed" if mean > median else "not right skewed"
    print(f"Revenue mean {mean:,.2f}, median {median:,.2f} -> {shape}")

    # Category comparison
    by_category = dataset.groupby("Category")["Revenue"].sum()
    print(f"Highest revenue category : {by_category.idxmax()} ({by_category.max():,.2f})")

    # Outliers (IQR)
    q1 = dataset["Revenue"].quantile(0.25)
    q3 = dataset["Revenue"].quantile(0.75)
    iqr = q3 - q1
    upper = q3 + 1.5 * iqr
    outliers = dataset[dataset["Revenue"] > upper]
    print(f"Revenue outliers (> {upper:,.2f}) : {len(outliers)}")

    # Correlation: strongest pair
    corr = dataset.select_dtypes("number").corr()
    pairs = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1)).stack()
    strongest = pairs.abs().idxmax()
    print(f"Strongest correlation    : {strongest[0]} vs {strongest[1]} ({pairs[strongest]:.2f})")


def main():
    dataset = create_dataset()
    show_insights(dataset)

    dashboard = build_dashboard(dataset)
    heatmap = plot_correlation(dataset)
    pairplot = plot_pairplot(dataset)

    dashboard.savefig(PROJECT_DIR / "eda_dashboard.png", dpi=150, bbox_inches="tight")
    heatmap.savefig(PROJECT_DIR / "correlation_heatmap.png", dpi=150, bbox_inches="tight")
    pairplot.savefig(PROJECT_DIR / "pair_plot.png", dpi=150, bbox_inches="tight")
    print("\nCharts saved as PNG files.")

    plt.show()  


main()