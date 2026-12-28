import pandas as pd
import numpy as np
import random
from pathlib import Path

np.random.seed(42)

CUSTOMER_COUNT = 1000
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day19-Customer-Segmentation")
OUTPUT_FILE = PROJECT_DIR / "customer_data.csv"

CITIES = ["Colombo", "Kandy", "Galle", "Jaffna", "Matara", "Kurunegala"]
CATEGORIES = ["Electronics", "Fashion", "Groceries", "Books", "Home"]
HEADER = ["CUSTOMER_ID", "AGE", "GENDER", "CITY", "INCOME", "PURCHASE_AMOUNT", "PRODUCT_CATEGORY"]


def create_dataset():
    datas = []

    purchase = np.random.randint(0, 100001, CUSTOMER_COUNT)
    never_bought = np.random.rand(CUSTOMER_COUNT) < 0.15
    purchase[never_bought] = 0

    for i in range(CUSTOMER_COUNT):
        customer_ID = 1001 + i
        age = random.randint(25, 60)
        gender = random.choice(["Male", "Female"])
        city = random.choice(CITIES)
        income = random.randint(20000, 200000)
        purchase_amount = int(purchase[i])
        product_category = random.choice(CATEGORIES)

        datas.append([customer_ID, age, gender, city, income, purchase_amount, product_category])

    return datas


def save_dataset(dataset):
    save_file = pd.DataFrame(dataset, columns=HEADER)
    save_file.to_csv(OUTPUT_FILE, index=False)

    print(f"'{OUTPUT_FILE}' created with 1000 records")


def main():
    dataset = create_dataset()
    save_dataset(dataset)


main()