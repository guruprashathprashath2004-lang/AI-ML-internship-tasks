import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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

def main():
    dataset = create_dataset()
    print(dataset.shape)
    print(dataset.head(10))

main()