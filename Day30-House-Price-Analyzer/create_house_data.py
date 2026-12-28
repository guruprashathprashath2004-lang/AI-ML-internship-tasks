import random
import pandas as pd
import numpy as np
from pathlib import Path

HOUSE_COUNT = 100
HEADER = ["HOUSE_ID", "AREA(sq.ft)", "BEDROOMS", "BATHROOMS", "AGE", "PRICE"]
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day30-House-Price-Analyzer")
DEFAULT_FILE = PROJECT_DIR / "house_data.csv"

random.seed(42)

def create_dataset():
    datas = []

    area_sq = np.random.randint(500, 3501, HOUSE_COUNT)
    bedrooms_count = np.random.randint(1, 5, HOUSE_COUNT)
    house_age = np.random.randint(1, 41, HOUSE_COUNT)
    prices = ((area_sq * 100) + (bedrooms_count * 5000) - (house_age * 800))

    prices[[2, 23, 49, 86]] = [900000, 750000, 20000, 25000]

    for i in range(HOUSE_COUNT):
        house_id = 101 + i
        area = area_sq[i]
        bedrooms = bedrooms_count[i]
        bathromms = random.randint(1, 6)
        age = house_age[i]
        price = prices[i]

        datas.append([house_id, area, bedrooms, bathromms, age, price])

    return datas


def save_dataset(dataset):
    rows = pd.DataFrame(dataset, columns=HEADER)
    rows.to_csv(DEFAULT_FILE, index=False)

    print(f"'{DEFAULT_FILE}' created with {len(rows)} records.")


def main():
    dataset = create_dataset()
    save_dataset(dataset)


main()

        