import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day23-Student-Performance-Visualizer")

SUBJECTS = ["Math", "Science", "Python", "AI"]
NAMES = ["Dhanu", "Anu", "Kumar", "Nimal", "Kamal", "Sunil", "Anoma", "Priya", "Dilani", "Kasun",
         "Saman", "Nisha", "Arun", "Meena", "Vijay", "Kavya", "Ajith", "Sanga", "Tharu", "Hasini"]

np.random.seed(42)

def create_dataset():
    Datas = []

    Datas = {"Student": NAMES}

    for subject in SUBJECTS:
        Datas[subject] = np.random.randint(35, 101, len(NAMES))
    return pd.DataFrame(Datas)


def get_grade(average):
    if average >= 75:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"


def add_total_avg_grade(dataset):
    dataset = dataset.copy()

    dataset["Total"] = dataset[SUBJECTS].sum(axis=1)
    dataset["Average"] = dataset[SUBJECTS].mean(axis=1).round(2)
    dataset["Grade"] = dataset["Average"].apply(get_grade)

    return dataset


def plot_line_chart(dataset):
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(dataset["Student"], dataset["Total"], marker="o", color="red", label="Total Marks")
    ax.set_title("Student vs Total  Marks")
    ax.set_xlabel("Student")
    ax.set_ylabel("Total Marks (out of 400)")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    return fig


def plot_bar_chart(dataset):
    fig, ax = plt.subplots(figsize=(11, 5))
    bars = ax.bar(dataset["Student"], dataset["Average"], color="steelblue", label="Average Marks")
    ax.bar_label(bars, fmt="%.0f", fontsize=8)
    ax.set_title("Student vs Average Marks")
    ax.set_xlabel("Student")
    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, 100)
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    fig.tight_layout()
    return fig


def plot_pie_chart(dataset):
    counts = dataset["Grade"].value_counts()
    counts = counts[counts > 0]                     

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(counts.index, title="Grades", loc="upper right")
    fig.tight_layout()
    return fig


def plot_top5(dataset):
    top5 = dataset.sort_values("Total", ascending=False).head(5)

    print("\n|==== TOP 5 STUDENTS ====|\n")
    print(top5[["Student", "Total", "Average", "Grade"]].to_string(index=False))

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(top5["Student"], top5["Total"], color="gold", label="Total Marks")
    ax.bar_label(bars)
    ax.set_title("Top 5 Students")
    ax.set_xlabel("Student")
    ax.set_ylabel("Total Marks")
    ax.legend()
    fig.tight_layout()
    return fig


def main():
    df = create_dataset()
    df = add_total_avg_grade(df)
    print(df[["Student", "Total", "Average", "Grade"]].to_string(index=False))

    line_fig = plot_line_chart(df)
    bar_fig = plot_bar_chart(df)
    pie_fig = plot_pie_chart(df)
    top_fig = plot_top5(df)

    line_fig.savefig(PROJECT_DIR / "line_chart.png", dpi=150)
    bar_fig.savefig(PROJECT_DIR / "bar_chart.png", dpi=150)
    pie_fig.savefig(PROJECT_DIR / "pie_chart.png", dpi=150)
    top_fig.savefig(PROJECT_DIR / "top5_chart.png", dpi=150)
    print("\nCharts saved as PNG files.")

    plt.show()         


main()
