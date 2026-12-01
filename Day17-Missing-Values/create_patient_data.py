import pandas as pd
import random

random.seed(42)

PATIENT_COUNT = 500
OUTPUT_FILE = "patients_data.csv"
MISSING_PER_COLUMN = 50

def create_dataset():
    datas = []

    for i in range(PATIENT_COUNT):
        patient_id = 1000 + i
        age = random.randint(18, 60)
        gender = random.choice(["Male", "Female"])
        bp = random.randint(90, 180)
        glucose = random.randint(70, 250)
        bmi = round(random.uniform(16, 40), 1)
        cholosterol = random.randint(120, 300)

        datas.append([patient_id, age, gender, bp, glucose, bmi, cholosterol])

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

def main():
    patient_dataset = create_dataset()
    patient_dataset = add_missing_value(patient_dataset)
    print(patient_dataset[498])

main()