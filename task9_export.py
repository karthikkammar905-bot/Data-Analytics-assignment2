import pandas as pd

df = pd.read_csv("students.csv")

# Process the data
for col in ["Maths", "Science", "English", "Attendance"]:
    df[col] = df[col].fillna(df[col].mean()).round(1)
df["Total"] = df["Maths"] + df["Science"] + df["English"]
df["Percentage"] = (df["Total"] / 300 * 100).round(2)

# Export to a new CSV file
df.to_csv("processed_students.csv", index=False)
print("File saved: processed_students.csv")

# Verify the exported file
check = pd.read_csv("processed_students.csv")
print("\nRows and columns in exported file:", check.shape)
print("Missing values in exported file  :", check.isnull().sum().sum())
print("Same as processed data?          :", check.equals(df))
print("\nFirst 5 rows of exported file:\n", check.head())
