''' Employee Data Analysis Project
Dataset: Employee Dataset (Kaggle)
Tasks:
● Load CSV using Pandas
● Calculate average salary, department count
● Filter employees above salary threshold 
● Export results to a new CSV
Skill Gain: Pandas, CSV handling, filtering'''

import pandas as pd

data = pd.read_csv("employee_salary_dataset.csv")

#print first 5 dataset rows
#print(data.head())

#calculate average salary 
avg = data["Monthly_Salary"].mean()
print("Average Salary :",round(avg,2))

# department count
dept_count = data["Department"].value_counts()
print(dept_count)

#Filter employees whose salary is above threshold
threshold = int(input("Threshold salary : "))
salary_above_threshold = data[data["Monthly_Salary"] > threshold]
print(salary_above_threshold)

salary_above_threshold.to_csv("high_salary_employees.csv",index=False)