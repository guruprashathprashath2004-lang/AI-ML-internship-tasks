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


def main():

    dataset = create_dataset()
    print(dataset.head(10).to_string())

main()
