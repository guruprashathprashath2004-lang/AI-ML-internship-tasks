import os
from pathlib import Path

import pandas as pd


def get_project_folder(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent

    current_folder = Path.cwd()
    if current_folder.name == folder_name:
        return current_folder

    return current_folder / folder_name


BASE_DIR = get_project_folder("Day34-Prediction-Error-Analyzer")
DATA_FILE = BASE_DIR / "student_scores.csv"
FEATURES = ["Study_Hours", "Attendance", "Assignment_Score", "Previous_Score"]
TARGET = "Exam_Score"


def load_dataset(filename):
    if not os.path.exists(filename):
        print(f"{filename} not found.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded {filename.name}: {len(dataset)} records")
    return dataset


def main():
    dataset = load_dataset(DATA_FILE)
    if dataset is None:
        return

    print(dataset.head().to_string(index=False))


main()