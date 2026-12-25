
import pandas as pd
import numpy as np

# Sample messy sales data
data = {
    "Customer": ["Suraj", "Aman", "Priya", "Suraj", None, "Aman"],
    "Product": ["Laptop", "Mobile", "Laptop", "Laptop", "Tablet", "Mobile"],
    "Sales": [50000, 20000, np.nan, 50000, 15000, 20000],
    "Quantity": [1, 2, 1, 1, 3, 2]
}

df = pd.DataFrame(data)

# Inspect data
print("Original Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Clean missing values
df["Customer"] = df["Customer"].fillna("Unknown")
df["Sales"] = df["Sales"].fillna(df["Sales"].median())

# Remove duplicate rows
df = df.drop_duplicates()

# Calculate total revenue
df["Revenue"] = df["Sales"] * df["Quantity"]

# Group sales by product
summary = df.groupby("Product")["Revenue"].sum()

print("\nCleaned Data:")
print(df)

print("\nProduct-wise Revenue:")
print(summary)

# Export cleaned data
df.to_csv("cleaned_sales.csv", index=False)
print("\nCleaned dataset exported successfully!")
