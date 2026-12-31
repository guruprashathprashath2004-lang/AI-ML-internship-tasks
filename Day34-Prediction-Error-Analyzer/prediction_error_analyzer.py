import os
from pathlib import Path
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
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


def train_model(dataset):
    X = dataset[FEATURES]
    y = dataset[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    model = LinearRegression()
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)

    return y_test, predicted


def calculate_metrics(actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    mse = mean_squared_error(actual, predicted)
    rmse = np.sqrt(mse)

    print("\n|==== MODEL ERROR METRICS ====|\n")
    print(f"MAE  : {mae:.2f}")
    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {rmse:.2f}")

    return mae, mse, rmse


def create_error_table(y_test, predicted):
    error_table = pd.DataFrame(
        {
            "Actual": y_test.values,
            "Predicted": predicted,
            "Error": y_test.values - predicted,
        }
    )

    error_table["Absolute Error"] = error_table["Error"].abs()
    error_table["Squared Error"] = error_table["Error"] ** 2

    print("\n|==== PREDICTION ERROR TABLE ====|\n")
    print(error_table.head(20).round(2).to_string(index=False))

    error_table.to_csv(
        BASE_DIR / "prediction_error_table.csv",
        index=False,
    )
    print("\nSaved prediction_error_table.csv")

    return error_table


def main():
    dataset = load_dataset(DATA_FILE)
    if dataset is None:
        return

    y_test, predicted = train_model(dataset)
    calculate_metrics(y_test, predicted)
    mae, mse, rmse = calculate_metrics(y_test, predicted)
    error_table = create_error_table(y_test, predicted)


main()