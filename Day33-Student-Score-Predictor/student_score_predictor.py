import os
from pathlib import Path
import matplotlib.pyplot as plt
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


def plot_actual_vs_predicted(results):
    fig, ax = plt.subplots(figsize=(8, 6))

    ax.scatter(
        results["Actual_Score"],
        results["Predicted_Score"],
        alpha=0.7,
        color="steelblue",
        label="Students",
    )

    lower = min(results["Actual_Score"].min(), results["Predicted_Score"].min())
    upper = max(results["Actual_Score"].max(), results["Predicted_Score"].max())
    ax.plot([lower, upper], [lower, upper], "r--", label="Ideal prediction")

    ax.set_title("Actual vs Predicted Exam Scores", fontweight="bold")
    ax.set_xlabel("Actual Exam Score")
    ax.set_ylabel("Predicted Exam Score")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    fig.savefig(BASE_DIR / "actual_vs_predicted.png", dpi=150)
    print("Saved actual_vs_predicted.png")
    plt.show()


def plot_regression_line(dataset, model):
    study_hours = np.linspace(
        dataset["Study_Hours"].min(),
        dataset["Study_Hours"].max(),
        100,
    )

    line_data = pd.DataFrame(
        {
            column: [dataset[column].median()] * len(study_hours)
            for column in FEATURES
        }
    )
    line_data["Study_Hours"] = study_hours
    predicted_scores = model.predict(line_data)

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.scatter(
        dataset["Study_Hours"],
        dataset["Exam_Score"],
        alpha=0.35,
        color="steelblue",
        label="Actual student scores",
    )
    ax.plot(
        study_hours,
        predicted_scores,
        color="darkorange",
        linewidth=2.5,
        label="Regression line",
    )

    ax.set_title("Study Hours and Predicted Exam Score", fontweight="bold")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Exam Score")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    fig.savefig(BASE_DIR / "regression_line.png", dpi=150)
    print("Saved regression_line.png")
    plt.show()

def analyze_residuals(results):
    mean_absolute_error = results["Absolute_Error"].mean()
    root_mean_squared_error = np.sqrt((results["Residual"] ** 2).mean())
    residual_std = results["Residual"].std()

    accurate = results[results["Absolute_Error"] <= 5]
    possible_outliers = results[
        results["Absolute_Error"] > 2 * residual_std
    ]

    print("\n|==== RESIDUAL ANALYSIS ====|\n")
    print("Residual = Actual Score - Predicted Score")
    print(f"Mean Absolute Error : {mean_absolute_error:.2f}")
    print(f"Root Mean Squared Error: {root_mean_squared_error:.2f}")
    print(f"Mean Residual       : {results['Residual'].mean():.2f}")
    print(f"Accurately predicted (error <= 5): {len(accurate)} students")
    print("Accurate student IDs:")
    print(accurate["Student_ID"].astype(int).tolist())

    print(f"\nPossible large-error records: {len(possible_outliers)}")
    print(
        possible_outliers[
            ["Student_ID", "Actual_Score", "Predicted_Score", "Residual"]
        ].round(2).to_string(index=False)
    )

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].scatter(
        results["Predicted_Score"],
        results["Residual"],
        alpha=0.7,
        color="steelblue",
    )
    axes[0].axhline(0, color="red", linestyle="--")
    axes[0].set_title("Residuals vs Predicted Scores")
    axes[0].set_xlabel("Predicted Score")
    axes[0].set_ylabel("Residual")
    axes[0].grid(True, alpha=0.3)

    axes[1].hist(results["Residual"], bins=18, color="seagreen")
    axes[1].axvline(0, color="red", linestyle="--")
    axes[1].set_title("Residual Distribution")
    axes[1].set_xlabel("Residual")
    axes[1].set_ylabel("Number of Students")
    axes[1].grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(BASE_DIR / "residual_analysis.png", dpi=150)
    print("\nSaved residual_analysis.png")
    print("Residual plot-ல் errors zero-வைச் சுற்றி pattern இல்லாமல் உள்ளனவா என்று பாருங்கள்.")
    print("அதிக absolute residual உள்ள records possible outliers ஆக இருக்கலாம்.")
    plt.show()


def show_top_10_errors(results):
    top_10 = results.nlargest(10, "Absolute_Error")

    print("\n|==== TOP 10 LARGEST PREDICTION ERRORS ====|\n")
    print(
        top_10[
            ["Student_ID", "Actual_Score", "Predicted_Score", "Residual", "Absolute_Error"]
        ].round(2).to_string(index=False)
    )

    top_10[
        ["Student_ID", "Actual_Score", "Predicted_Score", "Residual", "Absolute_Error"]
    ].to_csv(BASE_DIR / "top10_prediction_errors.csv", index=False)
    print("\nSaved top10_prediction_errors.csv")


def predict_new_students(model):
    new_students = pd.DataFrame(
        [
            [2, 70, 65, 60],
            [4, 80, 75, 70],
            [6, 90, 85, 80],
            [8, 95, 92, 88],
            [10, 100, 98, 95],
        ],
        columns=FEATURES,
    )

    new_students["Predicted_Exam_Score"] = model.predict(new_students).round(2)

    print("\n|==== FIVE NEW STUDENT PREDICTIONS ====|\n")
    print(new_students.to_string(index=False))


def main():
    dataset = load_dataset(DATA_FILE)
    model, X_test, y_test, predictions = train_model(dataset)
    results = create_results(dataset, y_test, predictions)

    print("\n|==== ACTUAL VS PREDICTED SCORES ====|\n")
    print(results[["Student_ID", "Actual_Score", "Predicted_Score"]]
          .round(2).to_string(index=False))

    print(f"\nTraining records: {len(dataset) - len(X_test)}")
    print(f"Testing records : {len(X_test)}")

    plot_actual_vs_predicted(results)
    plot_regression_line(dataset, model)
    analyze_residuals(results)
    show_top_10_errors(results)
    predict_new_students(model)


main()