import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("employees.csv")
print(df.head())

#Bar chart - Average Salary by Department
avg_salary=df.groupby("department")["salary"].mean()
plt.figure(figsize=(8,5))
bars=plt.bar(avg_salary.index,avg_salary.values)

plt.title("Average salary by department")
plt.xlabel("Department")
plt.ylabel("Average salary ($)")

plt.bar_label(bars,fmt="%.0f")

plt.tight_layout()
plt.savefig("average_salary_by_department.png")
plt.show

#Histogram - Salary Distribution
plt.figure(figsize=(8,5))

plt.hist(df["salary"],bins=5,edgecolor="black")

plt.title("Salary distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Exmployees")

plt.tight_layout()
plt.savefig("salary_distribution.png")
plt.show()

#Scatter plot- ID vs Salary by Department

plt.figure(figsize=(8,5))

for department in df["department"].unique():dept_data=df[df["department"]==department]

plt.scatter(dept_data["id"],
            dept_data["salary"],
            label=department)

plt.title("Employee Id vs Salary by Department")
plt.xlabel("Employee Id")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig("employee_salary_scatter.png")
plt.show()

#Line chart - Monthly sales

months=["Jan","Feb","Mar","Apr","May","Jun"]
sales=[12,15,14,18,22,25]

plt.figure(figsize=(8,5))
plt.plot(months,sales,marker="o",label="Monthy sales")
plt.title("Monthly sales trend")
plt.xlabel("Moonths")
plt.ylabel("Sales")
plt.legend()

plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

