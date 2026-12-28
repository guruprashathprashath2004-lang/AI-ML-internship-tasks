import pandas as pd
import os
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


FILE_NAME = _project_directory("Day19-Customer-Segmentation") / "customer_data.csv"

def load_csv_file(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Run create_customers.py first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset

def age_above_40(dataset):

    print()
    print("|==== Customers above age 40 ====|\n".center(90))

    result = dataset[dataset["AGE"] > 40].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")
        

def income_above_1L(dataset):

    print()
    print("|==== Customers with income > 100,000 ====|\n".center(90))

    result = dataset[dataset["INCOME"] > 100000].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")


def spend_above_50000(dataset):

    print()
    print("|==== Customers spending > 50,000 ====|\n".center(90))

    result = dataset[dataset["PURCHASE_AMOUNT"] > 50000].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")


def filter_city(dataset):

    print()
    print("|==== Colombo customers ====|\n".center(90))

    result = dataset[dataset["CITY"] == "Colombo"].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")


def high_income_and_spending(dataset):

    print()
    print("|==== High-income + high-spending customers ====|\n".center(90))

    result = dataset[(dataset["INCOME"] > 100000) & (dataset["PURCHASE_AMOUNT"] > 50000)].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")


def never_purchase(dataset):

    print()
    print("|==== Customers who have never purchased ====|\n".center(90))

    result = dataset[dataset["PURCHASE_AMOUNT"] == 0 ].reset_index(drop=True)
    print(result.head(10).to_string())
    print(f"\nCustomers found : {len(result)}")


def based_on_spend(dataset):

    spend_category = []

    for i in dataset["PURCHASE_AMOUNT"]:

        if i > 70000:
            spend_category.append("Premium")
        elif i > 30000:
            spend_category.append("Regular")
        else:
            spend_category.append("Low Value")

    dataset["SPEND_CATOGORY"] = spend_category

    print()
    print("|==== Customers based on spending (Low value, regular, Premium) ====|\n".center(90))

    print(dataset[["CUSTOMER_ID", "PURCHASE_AMOUNT", "SPEND_CATOGORY"]].head(10).to_string())


def main():
    dataset = load_csv_file(FILE_NAME)

    if dataset is None:
        return

    print(dataset.shape)

    age_above_40(dataset)
    income_above_1L(dataset)
    spend_above_50000(dataset)
    filter_city(dataset)
    high_income_and_spending(dataset)
    never_purchase(dataset)
    based_on_spend(dataset)

main()