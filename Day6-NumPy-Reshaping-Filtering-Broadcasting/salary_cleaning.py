import numpy as np
from pathlib import Path

def _project_directory(folder_name):
    if "__file__" in globals():
        return Path(__file__).resolve().parent
    current_dir = Path.cwd()
    return current_dir if current_dir.name == folder_name else current_dir / folder_name


PROJECT_DIR = _project_directory("Day6-NumPy-Reshaping-Filtering-Broadcasting")

EMPLOYEE_NUM = 20
HEADER = ["Employee ID", "Age", "Department", "Salary", "Experience", "Performance Score"]
DEPARTMENTS = ["HR", "IT", "Finance", "Sales"]

def create_employee_salary_dataset():

    np.random.seed(42)

    emp_id = np.arange(1, EMPLOYEE_NUM +1).astype(int)
    age = np.random.randint(22, 50, EMPLOYEE_NUM)
    dept_code = np.random.randint(0, len(DEPARTMENTS), EMPLOYEE_NUM)
    salary = np.round(np.random.uniform(30000, 50001, EMPLOYEE_NUM))
    exp = np.random.randint(0, 22, EMPLOYEE_NUM)
    perform = np.random.randint(50, 101, EMPLOYEE_NUM)

    exp = np.minimum(exp, age - 22)

    salary[[3, 9, 14]] = [-45000, -1, -72000]

    return np.column_stack((emp_id, age, dept_code, salary, exp, perform)).astype(object)


def display_dataset(salary_dataset,title):

    if len(salary_dataset) == 0:
        print("No employee records found!")
        return

    print(f"|==== {title} ====|\n".center(90))
    
    print("-" * 90)
    print("" .join(f"{head:<15}" for head in HEADER))
    print("-" * 90)

    for data in salary_dataset:
        print("".join(f"{float(value):<15.2f}" 
                      if i == 3 
                      else f"{int(value):<15}" 
                      for i, value in enumerate(data)
    ))


def replace_negative_salaries(salary_dataset):

    print(f"\nNegative Salaries Found : {np.sum(salary_dataset[:, 3] < 0)}")

    valid_avrg = np.mean(salary_dataset[salary_dataset[:, 3] > 0][:, 3])
    valid_avrg = round(valid_avrg, 2)   
    print(f"Replaced With Mean     : {valid_avrg:.2f}")

    salary_dataset[salary_dataset[:, 3] < 0, 3] = valid_avrg
    print("\nNegative salaries replaced successfully!\n")


def performance_filter(salary_dataset, title):

    print()
    print(f"|==== {title} ====|\n".center(90))
        
    print("-" * 90)
    print("" .join(f"{head:<15}" for head in HEADER))
    print("-" * 90)
    
    perfomace = salary_dataset[salary_dataset[:, 5] > 90]

    if len(perfomace) == 0:
            print("No high performance employees found!")
            return
    
    for data in perfomace:
        print("".join(f"{float(value):<15.2f}" 
                      if i == 3 
                      else f"{int(value):<15}" 
                      for i, value in enumerate(data)
        ))


def increase_salary(salary_dataset):

    percentage = salary_dataset.copy()

    percentage[:, 3] = np.round(
        percentage[:, 3].astype(float) * (1 + 10 / 100), 2
    )

    print()
    display_dataset(percentage, "SALARY AFTER 10% INCREASE")
    return percentage


def above_average(salary_dataset, title):

    print()
    print(f"|==== {title} ====|\n".center(90))

    salaries = salary_dataset[:, 3].astype(float)
    mean = round(np.mean(salaries), 2) 

    print(f"Average Salary : {mean:.2f}")

    above_avrg = salary_dataset[salaries > mean]

    print(f"Employees Found : {len(above_avrg)}")

    print("-" * 90)
    print("".join(f"{head:<15}" for head in HEADER))
    print("-" * 90)

    for data in above_avrg:
        print("".join(
            f"{float(value):<15.2f}" 
            if i == 3
            else f"{int(value):<15}"
            for i, value in enumerate(data)
        ))


def reshape_dataset(salary_dataset, title):

    print()
    reshaped = salary_dataset.reshape(2, 10, 6)

    print(f"|==== {title} ====|\n".center(90))
    print(f"Original Shape : {salary_dataset.shape}")
    print(f"Reshaped Shape : {reshaped.shape}  (2 groups x 10 employees x 6 columns)")

    print()
    display_dataset(reshaped[0][:3], "GROUP 1 (FIRST 3 EMPLOYEES)")
    return reshaped


def transpose_dataset(salary_dataset, title):

    print()
    transposed = salary_dataset.T

    print(f"|==== {title} ====|\n".center(90))
    print(f"Original Shape   : {salary_dataset.shape}")
    print(f"Transposed Shape : {transposed.shape}\n")

    for head, column in zip(HEADER, transposed):
        if head == "Salary":
            values = [round(float(v), 2) for v in column[:5]]
        else:
            values = [int(v) for v in column[:5]]
        print(f"{head:<18}: {values} ...")
    return transposed

def save_cleaned_dataset(
    salary_dataset,
    filename=PROJECT_DIR / "cleaned_employee_data.csv",
):

    numeric_data = salary_dataset.astype(float)    

    print("\n|==== CLEANED DATASET CHECK ====|\n")
    print(f"Negative Salaries Left : {np.sum(numeric_data[:, 3] < 0)}")
    print(f"Missing Values (NaN)   : {np.sum(np.isnan(numeric_data))}")

    np.savetxt(
        filename, numeric_data, delimiter=",",
        header=",".join(HEADER), comments="",
        fmt=["{%d}", "%d", "%d", "%.2f", "%d", "%d"],
    )
    print(f"\nCleaned dataset saved to {filename}")

def main():

    salary_dataset = create_employee_salary_dataset()
    display_dataset(salary_dataset, "EMPLOYEE DATA")
    replace_negative_salaries(salary_dataset)
    display_dataset(salary_dataset, "CLEANED EMPLOYEE DATA")
    performance_filter(salary_dataset, "HIGH Performance EMPLOYEES (>90)")
    final_data = increase_salary(salary_dataset)  
    above_average(salary_dataset, "ABOVE AVERAGE SALARY DATA")
    reshape_dataset(salary_dataset, "RESHAPED DATASET")
    transpose_dataset(salary_dataset, "TRANSPOSED DATASET")
    save_cleaned_dataset(final_data)

main()
