import os
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day32-House-Price-Prediction")
DATA_FILE = PROJECT_DIR / "house_data.csv"
FEATURE_COLUMNS = ["AREA(sq.ft)", "BEDROOMS", "BATHROOMS", "AGE"]
TARGET_COLUMN = "PRICE"

NEW_HOUSES = pd.DataFrame(
    [
        [1800, 3, 2, 5],
        [1200, 2, 1, 10],
        [2000, 3, 2, 8],
        [2500, 4, 3, 3],
        [900, 2, 1, 20],
    ],
    columns=FEATURE_COLUMNS,
)


def load_dataset(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Copy house_data.csv into this folder first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} records, {len(dataset.columns)} columns")
    return dataset


def prepare_features_target(dataset):
    required_columns = FEATURE_COLUMNS + [TARGET_COLUMN]
    missing_columns = [column for column in required_columns if column not in dataset.columns]

    if missing_columns:
        print(f"Required columns not found: {missing_columns}")
        return None, None

    features = dataset[FEATURE_COLUMNS]
    target = dataset[TARGET_COLUMN]
    return features, target


def train_model(features, target):
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
    )

    model = LinearRegression()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    return model, x_test, y_test, predictions


def display_model_results(model, x_test, y_test, predictions):
    comparison = pd.DataFrame(
        {
            "Actual Price": y_test.to_numpy(),
            "Predicted Price": predictions.round(2),
        },
        index=y_test.index,
    ).sort_index()

    print("\n|==== ACTUAL VS PREDICTED TEST PRICES ====|\n")
    print(comparison.to_string())

    print("\n|==== MODEL PARAMETERS ====|\n")
    for feature, coefficient in zip(FEATURE_COLUMNS, model.coef_):
        print(f"{feature:<15}: {coefficient:>12,.2f}")
    print(f"{'Intercept':<15}: {model.intercept_:>12,.2f}")

    print("\n|==== FIVE NEW HOUSE PREDICTIONS ====|\n")
    new_prices = model.predict(NEW_HOUSES)
    results = NEW_HOUSES.copy()
    results["Predicted Price"] = new_prices.round(2)
    print(results.to_string(index=False))

    print("\nExplanation:")
    print("The model learned coefficients and an intercept from the training houses.")
    print("It combines each house's feature values with those learned parameters to predict price.")
    print("The test comparison shows actual prices beside predictions for unseen houses.")


def main():
    dataset = load_dataset(DATA_FILE)
    if dataset is None:
        return

    features, target = prepare_features_target(dataset)
    if features is None:
        return

    model, x_test, y_test, predictions = train_model(features, target)
    display_model_results(model, x_test, y_test, predictions)


main()
