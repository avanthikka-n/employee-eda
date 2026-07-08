import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("employee_data.csv")

# Dataset information
print(df.info())
print("\nMissing Values:\n")
print(df.isnull().sum())

# -------------------
# Data Cleaning
# -------------------

# Fill missing Age values
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Department values
df["Department"] = df["Department"].fillna("Unknown")

# Remove duplicate employees
df = df.drop_duplicates(subset="EmployeeNumber")

# -------------------
# Feature
# -------------------

# Use YearsAtCompany as employee tenure
df["TenureYears"] = df["YearsAtCompany"]

# -------------------
# Visualization 1
# -------------------

sns.histplot(df["TenureYears"], bins=15, kde=True)

plt.title("Employee Tenure Distribution")
plt.xlabel("Years at Company")
plt.ylabel("Number of Employees")

plt.savefig("tenure_hist.png")
plt.show()

# -------------------
# Visualization 2
# -------------------

plt.figure(figsize=(8,5))

sns.boxplot(
    x="Department",
    y="PerformanceRating",
    data=df
)

plt.title("Performance Rating by Department")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("perf_by_dept.png")
plt.show()

# -------------------
# Analysis
# -------------------

print("\nAverage Performance Rating by Department\n")

print(
    df.groupby("Department")["PerformanceRating"]
      .mean()
      .sort_values(ascending=False)
)