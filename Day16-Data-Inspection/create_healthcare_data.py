import pandas as pd
import random
from pathlib import Path


random.seed(42)


PATIENT_COUNT = 60
HEADER = ["Patient_ID", "Age", "Gender", "Blood_Pressure", "Glucose", "Weight", "Appointment_Date"]
def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day16-Data-Inspection")
OUTPUT_FILE = PROJECT_DIR / "healthcare_data.csv"


def create_dataset():
    datas = []

    for i in range(PATIENT_COUNT):
        patient_id = 1001 + i
        age = random.randint(18, 25)
        gender = random.choice(["Male", "Female"])
        blood_pressure = random.randint(90, 180)
        glucose = random.randint(70, 250)
        weight = random.randint(45, 120)

        month = random.randint(1, 12)
        day = random.randint(1, 28)
        date = f"2026-{month:02d}-{day:02d}"

        datas.append([patient_id, age, gender, blood_pressure, glucose, weight, date])

    return datas


def add_problems(datas):

    # Missing values
    for data in [5, 17, 33, 48]:
        datas[data][4] = None          # Glucose missing
    for data in [9, 25, 41]:
        datas[data][5] = None          # Weight missing
    for data in [12, 38]:
        datas[data][3] = None          # Blood_Pressure missing

    # Incorrect age values
    datas[7][1] = -5
    datas[21][1] = 250
    datas[44][1] = 130
    datas[56][1] = 999

    # Wrong data types (text in number columns)
    datas[14][1] = "unknown"
    datas[30][1] = "forty"
    datas[50][3] = "high"
    datas[58][5] = "N/A"

    # Invalid dates
    datas[36][6] = "2026-13-40"
    datas[47][6] = "not available"

    # Duplicate patients (same row added again)
    for row_number in [2, 10, 22, 35]:
        datas.append(list(datas[row_number]))

    return datas


def save_datas(datas):
    dataset = pd.DataFrame(datas, columns=HEADER)
    dataset.to_csv(OUTPUT_FILE, index=False)

    print(f"{OUTPUT_FILE} created with {len(dataset)} records")


def main():
    datas = create_dataset()
    add_problems(datas)
    save_datas(datas)


main()