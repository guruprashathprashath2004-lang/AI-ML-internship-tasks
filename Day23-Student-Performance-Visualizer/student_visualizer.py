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

def main():
    dataset = create_dataset()
    print(dataset)

main()
