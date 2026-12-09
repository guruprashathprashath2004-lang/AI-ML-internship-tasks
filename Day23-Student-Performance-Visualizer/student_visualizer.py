import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SUBJECTS = ["Math", "Science", "Python", "AI"]
NAMES = ["Dhanu", "Anu", "Kumar", "Nimal", "Kamal", "Sunil", "Anoma", "Priya", "Dilani", "Kasun",
         "Saman", "Nisha", "Arun", "Meena", "Vijay", "Kavya", "Ajith", "Sanga", "Tharu", "Hasini"]

np.random.seed(42)

def create_dataset():
    Datas = []

    Datas = {"Names": NAMES}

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


def main():
    dataset = create_dataset()
    dataset = add_total_avg_grade(dataset)
    print(dataset)

main()
