import os
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def get_project_folder(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent

    current_folder = Path.cwd()
    if current_folder.name == folder_name:
        return current_folder

    return current_folder / folder_name


BASE_DIR = get_project_folder("Day33-Student-Score-Predictor")
BASE_DIR.mkdir(parents=True, exist_ok=True)

DATA_FILE = BASE_DIR / "student_scores.csv"
FEATURES = ["Study_Hours", "Attendance", "Assignment_Score", "Previous_Score"]
TARGET = "Exam_Score"
TEST_SIZE = 0.2
RANDOM_STATE = 42


def create_student_dataset():
    random = np.random.default_rng(RANDOM_STATE)
    records = 500

    study_hours = random.uniform(1, 10, records)
    attendance = random.uniform(55, 100, records)
    assignment_score = random.uniform(40, 100, records)
    previous_score = random.uniform(35, 100, records)

    exam_score = (
        3.2 * study_hours
        + 0.15 * attendance
        + 0.18 * assignment_score
        + 0.35 * previous_score
        + random.normal(0, 5, records)
    )

    exam_score[[43, 216, 400]] += [25, -24, 27]
    exam_score = np.clip(exam_score, 0, 100).round(2)

    return pd.DataFrame(
        {
            "Student_ID": np.arange(1, records + 1),
            "Study_Hours": study_hours.round(2),
            "Attendance": attendance.round(2),
            "Assignment_Score": assignment_score.round(2),
            "Previous_Score": previous_score.round(2),
            "Exam_Score": exam_score,
        }
    )


def load_dataset(filename):
    if not os.path.exists(filename):
        dataset = create_student_dataset()
        dataset.to_csv(filename, index=False)
        print(f"Created {filename.name} with {len(dataset)} records.")

    dataset = pd.read_csv(filename)
    print(f"Loaded {filename.name}: {len(dataset)} records")
    return dataset


def train_model(dataset):
    X = dataset[FEATURES]
    y = dataset[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )

    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    return model, X_test, y_test, predictions


def create_results(dataset, y_test, predictions):
    results = pd.DataFrame(
        {
            "Student_ID": dataset.loc[y_test.index, "Student_ID"],
            "Actual_Score": y_test,
            "Predicted_Score": predictions,
        },
        index=y_test.index,
    )

    results["Residual"] = results["Actual_Score"] - results["Predicted_Score"]
    results["Absolute_Error"] = results["Residual"].abs()
    return results


def main():
    dataset = load_dataset(DATA_FILE)
    model, X_test, y_test, predictions = train_model(dataset)
    results = create_results(dataset, y_test, predictions)

    print("\n|==== ACTUAL VS PREDICTED SCORES ====|\n")
    print(results[["Student_ID", "Actual_Score", "Predicted_Score"]]
          .round(2).to_string(index=False))

    print(f"\nTraining records: {len(dataset) - len(X_test)}")
    print(f"Testing records : {len(X_test)}")


main()