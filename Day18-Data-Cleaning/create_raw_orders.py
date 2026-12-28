import random
from datetime import datetime

import pandas as pd
from pathlib import Path

random.seed(42)

NUM_ORDERS = 1000
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day18-Data-Cleaning")
OUTPUT_FILE = PROJECT_DIR / "raw_orders.csv"

PRODUCTS = [
    ["Laptop", "Electronics", 150000],
    ["Smartphone", "Electronics", 90000],
    ["Headphones", "Electronics", 12000],
    ["Rice 5kg", "Groceries", 1500],
    ["Tea Packet", "Groceries", 650],
    ["Coconut Oil", "Groceries", 900],
    ["T-Shirt", "Clothing", 2500],
    ["Jeans", "Clothing", 6500],
    ["Sarong", "Clothing", 3200],
    ["Notebook", "Stationery", 350],
    ["Pen Box", "Stationery", 450],
    ["Backpack", "Stationery", 5500],
]

CITIES = ["Colombo", "Kandy", "Galle", "Jaffna", "Matara", "Kurunegala"]


def create_clean_rows():
    rows = []

    for i in range(NUM_ORDERS):
        order_id = f"ORD{10001 + i}"
        customer_id = f"CUST{random.randint(101, 400)}"

        item = random.choice(PRODUCTS)
        product = item[0]
        category = item[1]
        price = item[2]

        quantity = random.randint(1, 10)
        city = random.choice(CITIES)

        month = random.randint(1, 12)
        day = random.randint(1, 28)
        date = f"2026-{month:02d}-{day:02d}"

        rows.append([order_id, customer_id, product, category, quantity, price, city, date])

    return rows


def add_problems(rows):

    # 330 different rows, each row gets only ONE problem
    positions = random.sample(range(NUM_ORDERS), 330)

    missing_price_rows = positions[0:30]
    invalid_quantity_rows = positions[30:50]
    messy_city_rows = positions[50:200]
    other_date_rows = positions[200:330]

    # Missing prices
    for row_number in missing_price_rows:
        rows[row_number][5] = None

    # Invalid quantities (0 or negative)
    bad_values = [0, -1, -2, -5]
    for k in range(len(invalid_quantity_rows)):
        rows[invalid_quantity_rows[k]][4] = bad_values[k % 4]

        # Inconsistent city names
    for k in range(len(messy_city_rows)):
        row = rows[messy_city_rows[k]]
        if k % 3 == 0:
            row[6] = row[6].lower()            # colombo
        elif k % 3 == 1:
            row[6] = row[6].upper()            # COLOMBO
        else:
            row[6] = "  " + row[6] + " "       #   Colombo

    # Incorrect date formats
    for k in range(len(other_date_rows)):
        row = rows[other_date_rows[k]]
        date_object = datetime.strptime(row[7], "%Y-%m-%d")
        if k % 3 == 0:
            row[7] = date_object.strftime("%d/%m/%Y")      # 05/01/2026
        elif k % 3 == 1:
            row[7] = date_object.strftime("%d-%m-%Y")      # 05-01-2026
        else:
            row[7] = date_object.strftime("%d %b %Y")      # 05 Jan 2026

    # Duplicate orders: copy 25 rows that have no other problem
    clean_positions = []
    for i in range(NUM_ORDERS):
        if i not in positions:
            clean_positions.append(i)

    for row_number in random.sample(clean_positions, 25):
        rows.append(list(rows[row_number]))

    return rows


def save_rows(rows):
    columns = ["Order ID", "Customer ID", "Product", "Category", "Quantity", "Price", "City", "Order Date"]
    df = pd.DataFrame(rows, columns=columns)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"{OUTPUT_FILE} created with {len(df)} records.")


def main():
    rows = create_clean_rows()
    rows = add_problems(rows)
    save_rows(rows)


main()