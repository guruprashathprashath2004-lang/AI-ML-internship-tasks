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


def analyze_prediction_errors(error_table):
    average_error = error_table["Absolute Error"].mean()
    largest_error = error_table["Absolute Error"].max()
    smallest_error = error_table["Absolute Error"].min()

    largest_row = error_table.loc[
        error_table["Absolute Error"].idxmax()
    ]
    smallest_row = error_table.loc[
        error_table["Absolute Error"].idxmin()
    ]

    print("\n|==== PREDICTION ERROR ANALYSIS ====|\n")
    print(f"Average prediction error : {average_error:.2f}")
    print(f"Largest absolute error   : {largest_error:.2f}")
    print(f"Smallest absolute error  : {smallest_error:.2f}")

    print("\nLargest error row:")
    print(largest_row.round(2).to_string())

    print("\nSmallest error row:")
    print(smallest_row.round(2).to_string())

    top_5 = error_table.nlargest(5, "Absolute Error")
    top_5_squared_error = top_5["Squared Error"].sum()
    total_squared_error = error_table["Squared Error"].sum()
    contribution = top_5_squared_error / total_squared_error * 100

    print(
        f"\nTop 5 largest errors contribute "
        f"{contribution:.2f}% of the total squared error."
    )

    if contribution > 25:
        print("Large errors strongly affect MSE because MSE squares every error.")
    else:
        print("Large errors do not strongly dominate MSE.")


def compare_two_models(dataset):
    y = dataset[TARGET]

    model_1_features = FEATURES
    X_1 = dataset[model_1_features]

    X_train_1, X_test_1, y_train_1, y_test_1 = train_test_split(
        X_1,
        y,
        test_size=0.2,
        random_state=42,
    )

    model_1 = LinearRegression()
    model_1.fit(X_train_1, y_train_1)
    predicted_1 = model_1.predict(X_test_1)

    model_2_features = ["Study_Hours", "Previous_Score"]
    X_2 = dataset[model_2_features]

    X_train_2, X_test_2, y_train_2, y_test_2 = train_test_split(
        X_2,
        y,
        test_size=0.2,
        random_state=42,
    )

    model_2 = LinearRegression()
    model_2.fit(X_train_2, y_train_2)
    predicted_2 = model_2.predict(X_test_2)

    comparison = pd.DataFrame(
        {
            "Model": [
                "All 4 features",
                "Study Hours + Previous Score",
            ],
            "MAE": [
                mean_absolute_error(y_test_1, predicted_1),
                mean_absolute_error(y_test_2, predicted_2),
            ],
            "MSE": [
                mean_squared_error(y_test_1, predicted_1),
                mean_squared_error(y_test_2, predicted_2),
            ],
            "RMSE": [
                np.sqrt(mean_squared_error(y_test_1, predicted_1)),
                np.sqrt(mean_squared_error(y_test_2, predicted_2)),
            ],
        }
    ).round(2)

    print("\n|==== MODEL COMPARISON ====|\n")
    print(comparison.to_string(index=False))

    best_model = comparison.loc[
        comparison["MAE"].idxmin(),
        "Model",
    ]
    print(f"\nLower-MAE model: {best_model}")


def main():
    dataset = load_dataset(DATA_FILE)
    if dataset is None:
        return

    y_test, predicted = train_model(dataset)
    calculate_metrics(y_test, predicted)
    mae, mse, rmse = calculate_metrics(y_test, predicted)
    error_table = create_error_table(y_test, predicted)
    analyze_prediction_errors(error_table)
    compare_two_models(dataset)


main()