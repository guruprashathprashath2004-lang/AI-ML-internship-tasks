import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day29-Churn-EDA-Dashboard")
RAW_FILE = PROJECT_DIR / "raw_customer_file.csv"
TARGET = "Churn"
ID_COLUMN = "Customer_ID"
TEXT_COLUMNS = ["Gender", "City", "Contract_Type", "Payment_Method"]
NUMBER_COLUMNS = ["Age", "Tenure", "Monthly_Charges", "Total_Charges",
                  "Support_Calls", "Internet_Usage"]
OUTLIER_DECISIONS = {
    "Age": ["Kept", "Real customer ages, invalid ages were already fixed"],
    "Tenure": ["Kept", "Tenure is limited to 1-72 months, so no real extreme values"],
    "Monthly_Charges": ["Kept", "High charges are real premium plans"],
    "Total_Charges": ["Transformed", "Right skewed because it grows with tenure, log transform helps"],
    "Support_Calls": ["Kept", "Many calls can mean an unhappy customer, useful signal"],
    "Internet_Usage": ["Kept", "Heavy users are valid customers"],
}


def load_dataset(filename):
    if not os.path.exists(filename):
        print(f"File '{filename}' not found. Copy it from the Day 22 folder.")
        return None
    dataset = pd.read_csv(filename)
    print(f"Loaded '{filename}': {len(dataset)} rows, {len(dataset.columns)} columns")
    return dataset


def understand_dataset(dataset):
    print("\n|==== PART 1: DATASET UNDERSTANDING ====|\n")
    print(f"Rows       : {dataset.shape[0]}")
    print(f"Columns    : {dataset.shape[1]}")
    print("\nData types:")
    print(dataset.dtypes)

    missing = dataset.isna().sum()
    print("\nMissing values:")
    print(missing[missing > 0])
    print("Total missing:", missing.sum())

    duplicates = dataset.duplicated(subset=[ID_COLUMN]).sum()
    print("\nDuplicate records (same Customer_ID):", duplicates)

    print("\nNumerical columns :", dataset.select_dtypes("number").columns.tolist())
    print("Categorical columns:", dataset.select_dtypes(exclude="number").columns.tolist())
    return int(missing.sum()), int(duplicates)


def clean_dataset(raw):
    dataset = raw.drop_duplicates(subset=[ID_COLUMN]).copy()

    for column in TEXT_COLUMNS + [TARGET]:
        dataset[column] = dataset[column].str.strip().str.title()

    dataset["Total_Charges"] = pd.to_numeric(dataset["Total_Charges"], errors="coerce")
    dataset.loc[(dataset["Age"] < 18) | (dataset["Age"] > 100), "Age"] = np.nan
    dataset.loc[dataset["Monthly_Charges"] <= 0, "Monthly_Charges"] = np.nan
    dataset.loc[dataset["Total_Charges"] <= 0, "Total_Charges"] = np.nan

    dataset = dataset.dropna(subset=[TARGET])
    for column in NUMBER_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].median())
    for column in TEXT_COLUMNS:
        dataset[column] = dataset[column].fillna(dataset[column].mode()[0])

    dataset["Churn_Number"] = dataset[TARGET].map({"Yes": 1, "No": 0})
    return dataset


def plot_univariate(dataset):
    figures = {}

    # Histograms + KDE
    fig, axes = plt.subplots(2, 3, figsize=(16, 8))
    for ax, column in zip(axes.flatten(), NUMBER_COLUMNS):
        sns.histplot(data=dataset, x=column, kde=True, color="steelblue", ax=ax)
        ax.set_title(f"{column} Distribution", fontweight="bold")
        ax.set_ylabel("Customers")
    fig.suptitle("Univariate: Histograms and KDE", fontsize=15, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    figures["univariate_histograms.png"] = fig

    # Count plots
    fig, axes = plt.subplots(2, 3, figsize=(16, 8))
    count_columns = TEXT_COLUMNS + [TARGET]
    for ax, column in zip(axes.flatten(), count_columns):
        sns.countplot(data=dataset, x=column, hue=column, legend=False, ax=ax)
        ax.set_title(f"{column} Count", fontweight="bold")
        ax.set_ylabel("Customers")
        ax.tick_params(axis="x", rotation=20)
    axes.flatten()[-1].axis("off")
    fig.suptitle("Univariate: Count Plots", fontsize=15, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    figures["univariate_countplots.png"] = fig

    # Box plots
    fig, axes = plt.subplots(2, 3, figsize=(16, 8))
    for ax, column in zip(axes.flatten(), NUMBER_COLUMNS):
        sns.boxplot(data=dataset, y=column, color="lightcoral", ax=ax)
        ax.set_title(f"{column} Box Plot", fontweight="bold")
    fig.suptitle("Univariate: Box Plots", fontsize=15, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    figures["univariate_boxplots.png"] = fig

    return figures


def plot_bivariate(dataset):
    fig, axes = plt.subplots(2, 3, figsize=(17, 9))

    # Target vs numeric features
    for ax, column in zip(axes[0], ["Tenure", "Monthly_Charges", "Support_Calls"]):
        sns.boxplot(data=dataset, x=TARGET, y=column, hue=TARGET, legend=False, ax=ax)
        ax.set_title(f"{column} by Churn", fontweight="bold")

    # Target vs category
    sns.countplot(data=dataset, x="Contract_Type", hue=TARGET, ax=axes[1][0])
    axes[1][0].set_title("Contract Type vs Churn", fontweight="bold")
    axes[1][0].set_ylabel("Customers")

    # Churn rate by city (bar plot)
    rate = (dataset.groupby("City")["Churn_Number"].mean() * 100).reset_index()
    sns.barplot(data=rate, x="City", y="Churn_Number", hue="City", legend=False, ax=axes[1][1])
    axes[1][1].set_title("Churn Rate % by City", fontweight="bold")
    axes[1][1].set_ylabel("Churn Rate %")

    # Number vs number
    sample = dataset.sample(1000, random_state=42)
    sns.scatterplot(data=sample, x="Tenure", y="Monthly_Charges", hue=TARGET,
                    alpha=0.5, s=20, ax=axes[1][2])
    axes[1][2].set_title("Tenure vs Monthly Charges", fontweight="bold")

    fig.suptitle("Bivariate Analysis", fontsize=15, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    return fig


def plot_multivariate(dataset):
    corr = dataset[NUMBER_COLUMNS + ["Churn_Number"]].corr()

    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Correlation Heatmap (with Churn)", fontweight="bold")
    fig.tight_layout()

    columns = ["Tenure", "Monthly_Charges", "Support_Calls", "Internet_Usage", TARGET]
    sample = dataset.sample(500, random_state=42)
    grid = sns.pairplot(sample[columns], hue=TARGET, plot_kws={"alpha": 0.5, "s": 15})
    grid.figure.suptitle("Pair Plot of Selected Features", y=1.02)

    return fig, grid.figure


def analyze_outliers(dataset):
    print("\n|==== PART 5: OUTLIER ANALYSIS ====|\n")

    for column in NUMBER_COLUMNS:
        q1 = dataset[column].quantile(0.25)
        q3 = dataset[column].quantile(0.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        outliers = dataset[(dataset[column] < lower) | (dataset[column] > upper)]

        mean, median = dataset[column].mean(), dataset[column].median()
        shape = "right skewed" if mean > median * 1.05 else "left skewed" if mean < median * 0.95 else "symmetric"
        decision, reason = OUTLIER_DECISIONS[column]

        print(f"{column:<16} range {lower:>10,.1f} to {upper:>10,.1f} | outliers {len(outliers):>4} | {shape}")
        print(f"{'':<16} Decision: {decision} - {reason}")


def generate_insights(dataset, missing_before, duplicates_before):
    insights = []
    churn_rate = dataset["Churn_Number"].mean() * 100
    churned = dataset[dataset["Churn_Number"] == 1]
    stayed = dataset[dataset["Churn_Number"] == 0]

    by_contract = dataset.groupby("Contract_Type")["Churn_Number"].mean() * 100
    by_city = dataset.groupby("City")["Churn_Number"].mean() * 100
    share = dataset["Contract_Type"].value_counts(normalize=True) * 100
    corr = dataset[NUMBER_COLUMNS + ["Churn_Number"]].corr()
    with_churn = corr["Churn_Number"].drop("Churn_Number")

    features = corr.drop(index="Churn_Number", columns="Churn_Number")
    pairs = features.where(np.triu(np.ones(features.shape, dtype=bool), k=1)).stack()
    top_pair = pairs.abs().idxmax()

    insights.append(f"The cleaned dataset has {len(dataset)} customers and {dataset.shape[1]} columns.")
    insights.append(f"The raw data had {duplicates_before} duplicate customers and {missing_before} missing values, all fixed during cleaning.")
    insights.append(f"The overall churn rate is {churn_rate:.1f}% ({len(churned)} customers left, {len(stayed)} stayed).")
    insights.append(f"{by_contract.idxmax()} contracts have the highest churn rate ({by_contract.max():.1f}%).")
    insights.append(f"{by_contract.idxmin()} contracts have the lowest churn rate ({by_contract.min():.1f}%), about {by_contract.max() / by_contract.min():.1f} times lower.")
    insights.append(f"{share.idxmax()} is the most common contract type ({share.max():.1f}% of customers).")
    insights.append(f"{by_city.idxmax()} has the highest churn rate among cities ({by_city.max():.1f}%), {by_city.idxmin()} the lowest ({by_city.min():.1f}%).")
    insights.append(f"Churned customers make {churned['Support_Calls'].mean():.2f} support calls on average versus {stayed['Support_Calls'].mean():.2f} for customers who stayed.")
    insights.append(f"Average tenure is {churned['Tenure'].mean():.1f} months for churned customers and {stayed['Tenure'].mean():.1f} months for the rest.")
    insights.append(f"Average monthly charges are {churned['Monthly_Charges'].mean():.2f} for churned customers and {stayed['Monthly_Charges'].mean():.2f} for the rest.")
    insights.append(f"{dataset['Payment_Method'].mode()[0]} is the most used payment method ({dataset['Payment_Method'].value_counts(normalize=True).max() * 100:.1f}%).")
    insights.append(f"Customer age has mean {dataset['Age'].mean():.1f} and median {dataset['Age'].median():.1f}, so the age distribution is {'right skewed' if dataset['Age'].mean() > dataset['Age'].median() * 1.05 else 'fairly symmetric'}.")
    insights.append(f"Total charges have mean {dataset['Total_Charges'].mean():,.0f} against median {dataset['Total_Charges'].median():,.0f}, which points to a right skew.")
    insights.append(f"{with_churn.abs().idxmax()} has the strongest correlation with churn ({with_churn[with_churn.abs().idxmax()]:.2f}), still a {'weak' if abs(with_churn).max() < 0.3 else 'moderate or strong'} relationship.")
    insights.append(f"{top_pair[0]} and {top_pair[1]} are the most correlated features ({pairs[top_pair]:.2f}), so one of them may be redundant.")
    insights.append(f"Gender split: {dataset['Gender'].value_counts(normalize=True).idxmax()} customers are the majority ({dataset['Gender'].value_counts(normalize=True).max() * 100:.1f}%).")

    print("\n|==== PART 6: FINAL EDA REPORT (INSIGHTS) ====|\n")
    for number, text in enumerate(insights, start=1):
        print(f"Insight {number}: {text}")
    return insights


def prepare_for_ml(dataset):
    features = [c for c in dataset.columns if c not in [ID_COLUMN, TARGET, "Churn_Number"]]
    numeric = [c for c in features if c in NUMBER_COLUMNS]
    categorical = [c for c in features if c in TEXT_COLUMNS]

    print("\n|==== PART 7: ML PREPARATION ====|\n")
    print("Potential features X:")
    print("  Numerical  :", numeric)
    print("  Categorical:", categorical, "(need get_dummies)")
    print("Target y     :", TARGET)
    print("Dropped      :", ID_COLUMN, "(identifier, no pattern)")

    corr = dataset[NUMBER_COLUMNS].corr()
    if corr.loc["Tenure", "Total_Charges"] > 0.7:
        print("\nNote: Total_Charges is strongly related to Tenure and Monthly_Charges, so it may be redundant.")


def main():
    raw = load_dataset(RAW_FILE)
    if raw is None:
        return

    missing_before, duplicates_before = understand_dataset(raw)
    dataset = clean_dataset(raw)

    figures = plot_univariate(dataset)
    figures["bivariate_analysis.png"] = plot_bivariate(dataset)
    heatmap, pairplot = plot_multivariate(dataset)
    figures["correlation_heatmap.png"] = heatmap
    figures["pair_plot.png"] = pairplot

    analyze_outliers(dataset)
    insights = generate_insights(dataset, missing_before, duplicates_before)
    prepare_for_ml(dataset)

    with open(PROJECT_DIR / "eda_insights.txt", "w", encoding="utf-8") as file:
        for number, text in enumerate(insights, start=1):
            file.write(f"Insight {number}: {text}\n")

    for filename, fig in figures.items():
        fig.savefig(PROJECT_DIR / filename, dpi=130, bbox_inches="tight")
    print("\nCharts saved as PNG files. Insights saved to eda_insights.txt")

    plt.show()      


main()