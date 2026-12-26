
import pandas as pd

# Create a student dataset
data = {
    "Name": ["Aarav", "Riya", "Suraj", "Aditya", "Priya"],
    "Age": [20, 21, 20, 22, 21],
    "Marks": [85, 92, 95, 78, 89],
    "Department": ["CSE", "IT", "CSE", "ECE", "IT"]
}

df = pd.DataFrame(data)

# Display dataset
print("Student Dataset:")
print(df)

# Statistical analysis
print("\nDataset Summary:")
print(df.describe())

# Filter students scoring above 85
top_students = df[df["Marks"] > 85]

print("\nTop Performing Students:")
print(top_students)

# Department-wise average marks
print("\nDepartment Performance:")
print(df.groupby("Department")["Marks"].mean())

# Sort students by marks
print("\nRankings:")
print(df.sort_values(by="Marks", ascending=False))
