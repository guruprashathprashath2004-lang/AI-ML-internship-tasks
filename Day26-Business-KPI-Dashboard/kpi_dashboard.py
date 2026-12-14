import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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
    

def main():
    dataset = create_dataset()
    print(dataset)


main()