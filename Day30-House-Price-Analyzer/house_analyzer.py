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


def main():
    dataset = load_dataset(DEFAULT_FILE)
    print(dataset.head().to_string())

    fig, ax = plot_area_vs_price(dataset)
    plt.show()

main()