import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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

def main():

    dataset = create_dataset()
    find_outliers(dataset, "PURCHASE_AMOUNT")

    figures = {
        "income_vs_purchase.png" : plot_scatter(dataset, "INCOME", "PURCHASE_AMOUNT", "Income vs Purchase Amount"),
        "age_histogram.png"      : plot_histogram(dataset, "AGE", 15, "Customer Age Distribution"),
        "purchase_histogram.png" : plot_histogram(dataset, "PURCHASE_AMOUNT", 15, "Purchase Amount Distribution"),
        "visits_vs_purchase"     : plot_scatter(dataset, "WEBSITE_VISIT", "PURCHASE_AMOUNT", "Website Visits vs Purchase Amount")
    }

    for filename, fig in figures.items():
        fig.savefig(filename, dpi=150)
    print("Charts saved as PNG files.")

    plt.show()


main()
