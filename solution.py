import pandas as pd

# 1. Data Loading & Inspection
df = pd.read_csv("company_data.csv")
print("=== 1. First 10 rows ===")
print(df.head(10))
print("\nData types & non-null counts:")
df.info()
print("\nMissing values per column:")
print(df.isnull().sum())

# 2. Handling Missing Values
median_salary = df["Salary"].median()
df["Salary"] = df["Salary"].fillna(median_salary)
df["Bonus"] = df["Bonus"].fillna(0)
print("\n=== 2. After filling missing values ===")
print("Median salary used:", median_salary)
print(df.isnull().sum())

# 3. Data Cleaning: split Employee_Name
df[["First_Name", "Last_Name"]] = df["Employee_Name"].str.split(" ", n=1, expand=True)
df = df.drop(columns=["Employee_Name"])
print("\n=== 3. After splitting names ===")
print(df.head())

# 4. Filtering
Senior_IT = df[(df["Department"] == "IT") & (df["Years_Experience"] > 8)]
print("\n=== 4. Senior_IT ===")
print(Senior_IT)

# 5. Performance Mapping
def performance_level(score):
    if score > 80:
        return "High"
    elif score >= 50:
        return "Medium"
    else:
        return "Low"

df["Performance_Level"] = df["Evaluation_Score"].apply(performance_level)
print("\n=== 5. Performance_Level ===")
print(df[["First_Name", "Last_Name", "Evaluation_Score", "Performance_Level"]])

# 6. Department summary
summary = df.groupby("Department").agg(
    Total_Salary_Expense=("Salary", "sum"),
    Avg_Evaluation_Score=("Evaluation_Score", "mean"),
)
print("\n=== 6. Department summary ===")
print(summary)

# 7. Top 5 highest-paid employees
top5 = df.nlargest(5, "Salary")[["First_Name", "Last_Name", "Salary"]]
print("\n=== 7. Top 5 highest-paid ===")
print(top5)

# 8. 10% raise for Sales
df.loc[df["Department"] == "Sales", "Salary"] *= 1.10
print("\n=== 8. Sales after 10% raise ===")
print(df[df["Department"] == "Sales"][["First_Name", "Last_Name", "Salary"]])

# 9. Export
df.to_csv("final_employee_report.csv", index=False)
print("\n=== 9. Saved final_employee_report.csv ===")
