import pandas as pd

data = {
    "Name": ["Aarav", "Diya", "Kabir", "Meera", "Aarav"],
    "Department": ["IT", "HR", "IT", "Finance", "IT"],
    "Age": [21, 22, None, 24, 21],
    "Score": [88, 92, 76, None, 88]
}

df = pd.DataFrame(data)

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Score"] = df["Score"].fillna(df["Score"].median())

# Add result column
df["Result"] = df["Score"].apply(
    lambda x: "Pass" if x >= 50 else "Fail"
)

# Department-wise analysis
summary = df.groupby("Department").agg(
    Average_Age=("Age", "mean"),
    Average_Score=("Score", "mean"),
    Student_Count=("Name", "count")
).reset_index()

print("Cleaned Dataset:")
print(df)

print("\nDepartment Summary:")
print(summary)

# Export CSV files
df.to_csv("cleaned_students.csv", index=False)
summary.to_csv("department_summary.csv", index=False)
