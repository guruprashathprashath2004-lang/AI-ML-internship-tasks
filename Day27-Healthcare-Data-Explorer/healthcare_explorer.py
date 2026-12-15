import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

NUM_PATIENTS = 1000
COLORS = {"No": "seagreen", "Yes": "tomato"}


def create_dataset():
    np.random.seed(42) 
    n = NUM_PATIENTS

    age = np.random.randint(18, 86, n)
    gender = np.random.choice(["Male", "Female"], n)
    bmi = np.round(np.random.normal(26, 4, n), 1)
    blood_pressure = np.random.randint(90, 181, n)
    glucose = np.random.randint(70, 251, n)
    cholesterol = np.random.randint(130, 301, n)

    risk = 0.25 + (bmi - 26) * 0.03 + (glucose - 140) * 0.003 + (age - 50) * 0.004
    risk = np.clip(risk, 0.03, 0.95)
    disease = np.where(np.random.rand(n) < risk, "Yes", "No")

    outlier_rows = np.random.choice(n, 6, replace=False)
    bmi[outlier_rows] = [48.0, 52.5, 15.0, 50.0, 14.5, 55.0]

    return pd.DataFrame({
        "Age": age,
        "Gender": gender,
        "BMI": bmi,
        "Blood_Pressure": blood_pressure,
        "Glucose": glucose,
        "Cholesterol": cholesterol,
        "Disease_Status": disease,
    })


def plot_age_histogram(ax, dataset):
    sns.histplot(data=dataset, x="Age", bins=20, kde=True, color="steelblue", ax=ax)
    ax.set_title("Age Distribution", fontweight="bold")
    ax.set_xlabel("Age")
    ax.set_ylabel("Number of Patients")


def plot_disease_count(ax, dataset):
    sns.countplot(data=dataset, x="Disease_Status", hue="Disease_Status",
                  palette=COLORS, legend=False, ax=ax)
    ax.set_title("Disease Count", fontweight="bold")
    ax.set_xlabel("Disease Status")
    ax.set_ylabel("Number of Patients")


def plot_bmi_boxplot(ax, dataset):
    sns.boxplot(data=dataset, x="Disease_Status", y="BMI", hue="Disease_Status",
                palette=COLORS, legend=False, ax=ax)
    ax.set_title("BMI by Disease Status", fontweight="bold")
    ax.set_xlabel("Disease Status")
    ax.set_ylabel("BMI")


def plot_age_vs_glucose(ax, dataset):
    sns.scatterplot(data=dataset, x="Age", y="Glucose", hue="Disease_Status",
                    palette=COLORS, alpha=0.5, s=20, ax=ax)
    ax.set_title("Age vs Glucose", fontweight="bold")
    ax.set_xlabel("Age")
    ax.set_ylabel("Glucose")


def plot_gender_vs_disease(ax, dataset):
    sns.countplot(data=dataset, x="Gender", hue="Disease_Status", palette=COLORS, ax=ax)
    ax.set_title("Gender vs Disease Status", fontweight="bold")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Number of Patients")
    ax.legend(title="Disease Status")

def build_charts(dataset):
    fig, axes = plt.subplots(2, 3, figsize=(17, 9))

    plot_age_histogram(axes[0][0], dataset)
    plot_disease_count(axes[0][1], dataset)
    plot_bmi_boxplot(axes[0][2], dataset)
    plot_age_vs_glucose(axes[1][0], dataset)
    plot_gender_vs_disease(axes[1][1], dataset)
    axes[1][2].axis("off")          

    fig.suptitle("Healthcare Data Explorer", fontsize=16, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    return fig


def main():
    dataset = create_dataset()
    build_charts(dataset)
    plt.show()


main()