import random

import pandas as pd
from pathlib import Path

random.seed(42)

NUM_RECORDS = 2000
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day20-Sorting-Grouping")
OUTPUT_FILE = PROJECT_DIR / "sales_records.csv"

SALESPEOPLE = ["Kamal", "Nimal", "Sunil", "Amal", "Ruwan", "Kasun", "Dilani", "Nadeesha", "Saman", "Chamari"]
REGIONS = ["Western", "Central", "Southern", "Northern", "Eastern"]


PRODUCTS = [
    ["Laptop", "Electronics", 150000, 12],
    ["Smartphone", "Electronics", 90000, 12],
    ["Headphones", "Electronics", 12000, 15],
    ["Rice 5kg", "Groceries", 1500, 8],
    ["Tea Packet", "Groceries", 650, 10],
    ["Coconut Oil", "Groceries", 900, 9],
    ["T-Shirt", "Clothing", 2500, 25],
    ["Jeans", "Clothing", 6500, 22],
    ["Sarong", "Clothing", 3200, 28],
    ["Notebook", "Stationery", 350, 30],
    ["Pen Box", "Stationery", 450, 32],
    ["Backpack", "Stationery", 5500, 26],
]


def create_sales_rows():
    rows = []

    for i in range(NUM_RECORDS):
        order_id = f"ORD{20001 + i}"
        salesperson = random.choice(SALESPEOPLE)
        region = random.choice(REGIONS)

        item = random.choice(PRODUCTS)
        product = item[0]
        category = item[1]
        price = item[2]
        profit_percent = item[3]

        quantity = random.randint(1, 10)
        revenue = quantity * price
        profit = revenue * profit_percent // 100

        rows.append([order_id, salesperson, region, product, category, quantity, revenue, profit])

    return rows


def save_rows(rows):
    columns = ["Order_ID", "Salesperson", "Region", "Product", "Category", "Quantity", "Revenue", "Profit"]
    df = pd.DataFrame(rows, columns=columns)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"{OUTPUT_FILE} created with {len(df)} records.")


def main():
    rows = create_sales_rows()
    save_rows(rows)


main()
