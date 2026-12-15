import pandas as pd

df = pd.read_csv("students.csv")

# Select specific columns
print("Selected columns:\n", df[["Name", "Branch", "Maths"]].head())

# Select specific rows
print("\nFirst 3 rows (iloc):\n", df.iloc[0:3][["Name", "Branch", "Maths"]])
print("\nRow with index 5 (loc):\n", df.loc[5, ["Name", "Branch", "Maths"]])

# Filter on one condition
high_maths = df[df["Maths"] > 80]
print("\nStudents with Maths above 80:\n", high_maths[["Name", "Maths"]])

# Filter on multiple conditions
cse_good = df[(df["Branch"] == "CSE") & (df["Science"] >= 60)]
print("\nCSE students with Science >= 60:\n", cse_good[["Name", "Branch", "Science"]])

either = df[(df["Maths"] > 90) | (df["English"] > 90)]
print("\nMaths above 90 OR English above 90:\n", either[["Name", "Maths", "English"]])

# Sorting
print("\nSorted by Maths (ascending):\n",
      df.sort_values("Maths")[["Name", "Maths"]].head())
print("\nSorted by Maths (descending):\n",
      df.sort_values("Maths", ascending=False)[["Name", "Maths"]].head())
