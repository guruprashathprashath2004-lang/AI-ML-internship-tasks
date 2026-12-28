import os
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day31-House-Data-Preparation")
DATA_FILE = PROJECT_DIR / "house_data.csv"
FEATURE_COLUMNS = ["AREA(sq.ft)", "BEDROOMS", "BATHROOMS", "AGE"]
TARGET_COLUMN = "PRICE"


def load_dataset(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Copy house_data.csv into this folder first.")
        return None

    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} records, {len(dataset.columns)} columns")
    return dataset


def inspect_dataset(dataset):
    print("\n|==== HOUSE DATASET INSPECTION ====|\n")
    print(f"Shape   : {dataset.shape} (rows, columns)")
    print(f"Columns : {dataset.columns.tolist()}")
    print("\nData types:")
    print(dataset.dtypes)
    print("\nFirst 5 records:")
    print(dataset.head().to_string(index=False))


def prepare_features_target(dataset):
    required_columns = FEATURE_COLUMNS + [TARGET_COLUMN]
    missing_columns = [column for column in required_columns if column not in dataset.columns]

    if missing_columns:
        print(f"Required columns not found: {missing_columns}")
        return None, None

    features = dataset[FEATURE_COLUMNS]
    target = dataset[TARGET_COLUMN]

    print("\n|==== FEATURES AND TARGET ====|\n")
    print(f"Features (X) : {FEATURE_COLUMNS}")
    print(f"Target (y)   : {TARGET_COLUMN}")
    return features, target


def split_dataset(features, target, test_size):
    return train_test_split(
        features,
        target,
        test_size=test_size,
        random_state=42,
    )


def display_split_summary(title, split_data):
    x_train, x_test, y_train, y_test = split_data

    print(f"\n|==== {title} TRAIN/TEST SPLIT ====|\n")
    print(f"Total Records     : {len(x_train) + len(x_test)}")
    print(f"Training Records  : {len(x_train)}")
    print(f"Testing Records   : {len(x_test)}")
    print(f"Number of Features: {x_train.shape[1]}")
    print(f"Target Column     : {TARGET_COLUMN}")
    print(f"Training target records: {len(y_train)}")
    print(f"Testing target records : {len(y_test)}")


def main():
    dataset = load_dataset(DATA_FILE)
    if dataset is None:
        return

    inspect_dataset(dataset)
    features, target = prepare_features_target(dataset)
    if features is None:
        return

    split_80_20 = split_dataset(features, target, test_size=0.2)
    display_split_summary("80/20", split_80_20)

    split_70_30 = split_dataset(features, target, test_size=0.3)
    display_split_summary("70/30 COMPARISON", split_70_30)


main()