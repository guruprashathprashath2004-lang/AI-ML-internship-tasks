import pandas as pd
import random
from pathlib import Path

random.seed(42)

PATIENT_COUNT = 500
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day17-Missing-Values")
OUTPUT_FILE = PROJECT_DIR / "patients_data.csv"
MISSING_PER_COLUMN = 50
COLUMNS = ["Patient_ID", "Age", "Gender", "Blood_Pressure", "Glucose", "BMI", "Cholesterol"]
    

def create_dataset():
    datas = []

    for i in range(PATIENT_COUNT):
        patient_id = 1000 + i
        age = random.randint(18, 60)
        gender = random.choice(["Male", "Female"])
        bp = random.randint(90, 180)
        glucose = random.randint(70, 250)
        bmi = round(random.uniform(16, 40), 1)
        cholesterol = random.randint(120, 300)

        datas.append([patient_id, age, gender, bp, glucose, bmi, cholesterol])

    return datas


def add_missing_value(patient_dataset):
    columns = [1, 2, 3, 4, 5, 6]

    chosen_row = random.sample(range(495), 300)

    for i, column in enumerate(columns):
        start = i * MISSING_PER_COLUMN
        end = start + MISSING_PER_COLUMN

        for row in chosen_row[start:end]:
            patient_dataset[row][column] = None


    for row in range(495, 500):
        for column in [1, 3, 4, 5]:
            patient_dataset[row][column] = None

    return patient_dataset


def save_dataset(patient_dataset):
    save = pd.DataFrame(patient_dataset, columns=COLUMNS)
    save.to_csv(OUTPUT_FILE, index=False)

    print(f"{OUTPUT_FILE} created with {len(save)} records.")
    print(f"Missing values created: {save.isnull().sum().sum()}")


def main():
    patient_dataset = create_dataset()
    patient_dataset = add_missing_value(patient_dataset)
    save_dataset(patient_dataset)

main()