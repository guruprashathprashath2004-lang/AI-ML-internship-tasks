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

def main():
    patient_dataset = create_dataset()
    print(len(patient_dataset))
    print(patient_dataset[0])

main()