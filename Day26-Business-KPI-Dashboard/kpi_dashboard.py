import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day26-Business-KPI-Dashboard")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def create_dataset():
    np.random.seed(42)    # ovvoru run-kum same data

    revenue = np.random.randint(800000, 1500001, 12)
    expenses = (revenue * np.random.uniform(0.60, 0.80, 12)).astype(int)
    profit = revenue - expenses                              # logical: revenue - expenses
    orders = np.random.randint(500, 1501, 12)
    customers = 1000 + np.cumsum(np.random.randint(50, 200, 12))   # slow-a increase

    return pd.DataFrame({
        "Month": MONTHS,
        "Revenue": revenue,
        "Profit": profit,
        "Orders": orders,
        "Customers": customers,
        "Expenses": expenses,
    })


def style_axes(ax, title, xlabel, ylabel):
    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    ax.legend()



def plot_revenue(ax, dataset):
    ax.plot(dataset["Month"], dataset["Revenue"], marker="o", color="green", linewidth=2, label="Revenue")
    style_axes(ax, "Revenue Trend", "Month", "Revenue")



def plot_profit(ax, dataset, best_month):
    ax.plot(dataset["Month"], dataset["Profit"], marker="s", color="blue", linewidth=2, label="Profit")
    style_axes(ax, "Profit Trend", "Month", "Profit")


def plot_orders(ax, dataset):
    ax.bar(dataset["Month"], dataset["Orders"], color="steelblue", label="Orders")
    style_axes(ax, "Monthly Orders", "Month", "Number of Orders")


def plot_customers(ax, dataset):
    ax.plot(dataset["Month"], dataset["Customers"], marker="^", color="purple", linewidth=2, label="Customers")
    style_axes(ax, "Customer Growth", "Month", "Total Customers")    


def build_dashboard(dataset):
    best_month = dataset.loc[dataset["Profit"].idxmax(), "Month"]

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    plot_revenue(axes[0][0], dataset)
    plot_profit(axes[0][1], dataset, best_month)
    plot_orders(axes[1][0], dataset)
    plot_customers(axes[1][1], dataset)

    for ax in axes.flatten():
        ax.tick_params(axis="x", rotation=45)

    fig.suptitle("Business KPI Dashboard", fontsize=16, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    return fig


def plot_profit(ax, dataset, best_month):
    ax.plot(dataset["Month"], dataset["Profit"], marker="s", color="blue", linewidth=2, label="Profit")

    best_value = dataset.loc[dataset["Month"] == best_month, "Profit"].iloc[0]
    ax.scatter([best_month], [best_value], color="red", s=140, zorder=5, label="Best Month")
    ax.annotate(f"Best: {best_month}", xy=(best_month, best_value),
                xytext=(0, 12), textcoords="offset points", ha="center", fontweight="bold")

    style_axes(ax, "Profit Trend", "Month", "Profit")

    
def main():
    dataset = create_dataset()
    best_month = dataset.loc[dataset["Profit"].idxmax(), "Month"]
    print(f"Best-performing month (highest profit): {best_month}")

    fig = build_dashboard(dataset)
    fig.savefig(PROJECT_DIR / "kpi_dashboard.png", dpi=150, bbox_inches="tight")
    print("Dashboard saved as kpi_dashboard.png")

    plt.show()   


main()