import pandas as pd

df = pd.read_csv("students.csv")

print("Dataset BEFORE handling missing values:\n", df)

# Identify missing values
print("\nMissing values (True = missing):\n", df.isnull().head())
print("\nMissing values in each column:\n", df.isnull().sum())
print("Total missing values:", df.isnull().sum().sum())

# Method 1: remove rows with missing values
dropped = df.dropna()
print("\nAfter dropna():", dropped.shape[0], "rows left out of", df.shape[0])

# Method 2: fill missing values
filled = df.copy()
filled["Maths"] = filled["Maths"].fillna(filled["Maths"].mean().round(1))
filled["Science"] = filled["Science"].fillna(filled["Science"].median())
filled["English"] = filled["English"].fillna(filled["English"].mean().round(1))
filled["Attendance"] = filled["Attendance"].fillna(filled["Attendance"].median())

print("\nDataset AFTER filling missing values:\n", filled)
print("\nMissing values after filling:\n", filled.isnull().sum())
