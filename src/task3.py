# Week 1 Assessment - Task 3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. NumPy marks array (4 students x 3 subjects)
marks = np.array([[78, 85, 90],
                  [65, 70, 72],
                  [92, 88, 95],
                  [55, 60, 58]])

print("Shape :", marks.shape)
print("Student averages :", marks.mean(axis = 1).round(2))
print("Subject averages :", marks.mean(axis = 0).round(2))

# broadcasting : the single number 5 is added to every value
grace = marks + 5
print("With grace marks :")
print(grace)

# weighted scores
weights = np.array([0.3, 0.3, 0.4])
print("Weighted scores :", np.dot(marks, weights).round(2))

# 2. Pandas basics with employees.csv
df = pd.read_csv("employees.csv")
df.info()
print(df.describe())

# loc : names of Chennai employees
print("Chennai :", df.loc[df["city"] == "Chennai", "name"].tolist())

# iloc : first 3 rows, columns 1 and 2
print(df.iloc[0:3, 1:3])

# filtering : salary above 50000
print(df[df["salary"] > 50000])

# 3. messy data (my own file) and cleaning
dirty = pd.read_csv("employees_messy.csv")
print("Before :", len(dirty), "rows | missing salaries :", dirty["salary"].isna().sum(),
      "| duplicates :", dirty.duplicated().sum())

# remove the duplicate first, then fill missing salaries with the median
clean = dirty.drop_duplicates().copy()
median_salary = clean["salary"].median()
clean["salary"] = clean["salary"].fillna(median_salary)

# salary was float because of the missing values, change it back to int
clean["salary"] = clean["salary"].astype(int)

print("After :", len(clean), "rows | missing salaries :", clean["salary"].isna().sum(),
      "| duplicates :", clean.duplicated().sum(), "| median used :", median_salary)

# 4. groupby and merge
departments = pd.read_csv("departments.csv")

dept_summary = clean.groupby("department", sort = False).agg(
    headcount = ("id", "count"),
    avg_salary = ("salary", "mean"),
    max_salary = ("salary", "max")
).reset_index()
dept_summary["avg_salary"] = dept_summary["avg_salary"].round(0)
print(dept_summary)

parts = [f"{row['department']} {row['headcount']}" for _, row in dept_summary.iterrows()]
print("Headcount :", " | ".join(parts))

inner = pd.merge(dept_summary, departments, on = "department", how = "inner")
left = pd.merge(departments, dept_summary, on = "department", how = "left")
outer = pd.merge(dept_summary, departments, on = "department", how = "outer")
print("Inner join rows :", len(inner), "| Left join rows :", len(left), "| Outer join rows :", len(outer))

# department with no employees has no headcount after the outer join
no_employees = outer[outer["headcount"].isna()]["department"].tolist()
print("Outer join : department with no employees :", ", ".join(no_employees))

# 5. four charts
# bar chart
plt.bar(dept_summary["department"], dept_summary["avg_salary"], color = "skyblue", label = "Average salary")
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.savefig("chart_bar.png")
plt.close()
print("Insight (bar) : Finance has the highest average salary and sales has the lowest.")

# histogram
plt.hist(clean["salary"], bins = 5, color = "orange", edgecolor = "black", label = "Employees")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.savefig("chart_histogram.png")
plt.close()
print("Insight (histogram) : Most employees (3 out of 8) earn between 54000 and 66000, and only one earn above 78000")

# scatter plot
for dept in clean["department"].unique():
    part = clean[clean["department"] == dept]
    plt.scatter(part["id"], part["salary"], label = dept)
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("chart_scatter.png")
plt.close()
print("Insight (scatter) : Finance has the highest salary (90000) and Sales has the lowest (30000), and salary does not grow with employee id.")

# line chart
students = ["Student 1", "Student 2", "Student 3", "Student 4"]
subjects = ["Maths", "Science", "English"]
for i, subject in enumerate(subjects):
    plt.plot(students, marks[:, i], marker = "o", label = subject)
plt.title("Marks of Each Student")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.legend()
plt.savefig("chart_line.png")
plt.close()
print("Insight (line) : Student 3 scores highest in all subjects and Student 4 scores lowest.")