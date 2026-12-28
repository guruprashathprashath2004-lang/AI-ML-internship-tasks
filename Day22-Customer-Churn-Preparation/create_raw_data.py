import pandas as pd
import numpy as np
import random
from pathlib import Path

random.seed(42)
np.random.seed(42)

CUSTOMER_COUNT = 5000
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day22-Customer-Churn-Preparation")
RAW_DATA_FILE = PROJECT_DIR / "raw_customer_file.csv"
HEADER = ["Customer_ID", "Age", "Gender", "City", "Tenure", "Monthly_Charges", "Total_Charges", "Contract_Type", "Payment_Method", "Support_Calls", "Internet_Usage", "Churn"]

def create_dataset():
    raw_data = []

    income = np.round(np.random.uniform(20, 150, CUSTOMER_COUNT), 2)
    usage = np.round(np.random.uniform(5, 500, CUSTOMER_COUNT), 1)

    c_type  = np.random.choice(["Month-to-Month", "One Year", "Two Year"], CUSTOMER_COUNT)
    
    churn_chance = np.where(
        c_type == "Month-to-Month",
        0.45,
        np.where(c_type == "One Year", 0.15, 0.05) 
    )

    churn_values = np.where(
        np.random.rand(CUSTOMER_COUNT) < churn_chance,
        "Yes",
        "No"        
    )
    

    for i in range(CUSTOMER_COUNT):
        customer_id    = f"{i + 1:04d}"
        age            = random.randint(18, 70)
        gender         = random.choice(["Male", "Female"])
        city           = random.choice(["Badulla", "Colombo", "Kandy", "Galle", "Jaffna"])
        tenure         = random.randint(1, 50)
        monthly_income = income[i]
        total_charges  = monthly_income * tenure
        contract_type  = c_type[i]
        payment_method = random.choice(["Credit Card", "Bank Transfer", "Cash"])
        support_calls  = random.randint(1, 9)
        internet_usage = usage[i]
        churn          = churn_values[i]

        raw_data.append([customer_id, age, gender, city, tenure, monthly_income, total_charges, 
                         contract_type, payment_method, support_calls, internet_usage, churn]) 

    return raw_data


def add_problems(dataset):
    n = len(dataset)

    # Missing values
    dataset.loc[np.random.choice(n, 100, replace=False), "Age"] = np.nan
    dataset.loc[np.random.choice(n, 80, replace=False), "Gender"] = np.nan
    dataset.loc[np.random.choice(n, 60, replace=False), "Monthly_Charges"] = np.nan
    dataset.loc[np.random.choice(n, 60, replace=False), "Total_Charges"] = np.nan
    dataset.loc[np.random.choice(n, 70, replace=False), "Internet_Usage"] = np.nan

    # Invalid ages
    dataset.loc[[10, 50, 300, 700], "Age"] = [200, -3, 150, 5]

    # Invalid charges
    dataset.loc[[15, 25, 35], "Monthly_Charges"] = [-50, 0, -10]
    dataset.loc[[45, 55], "Total_Charges"] = [-100, 0]

    # Inconsistent text
    rows = np.random.choice(n, 150, replace=False)
    dataset.loc[rows, "City"] = dataset.loc[rows, "City"].str.upper()
    rows = np.random.choice(n, 150, replace=False)
    dataset.loc[rows, "City"] = " " + dataset.loc[rows, "City"].str.lower() + " "
    rows = np.random.choice(n, 150, replace=False)
    dataset.loc[rows, "Churn"] = dataset.loc[rows, "Churn"].str.lower()
    rows = np.random.choice(n, 100, replace=False)
    dataset.loc[rows, "Gender"] = dataset.loc[rows, "Gender"].str.upper()

    # 100 duplicate customers
    dataset = pd.concat([dataset, dataset.iloc[:100]], ignore_index=True)
    return dataset


def main():
    dataset = create_dataset()
    dataset = pd.DataFrame(dataset, columns=HEADER)
    dataset = add_problems(dataset)
    dataset.to_csv(RAW_DATA_FILE, index=False)
    print(f"Saved {RAW_DATA_FILE}: {dataset.shape}")

main()