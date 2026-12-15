import pandas as pd

students = pd.read_csv("students.csv")
departments = pd.read_csv("departments.csv")

# Fill missing values so the numbers are complete
for col in ["Maths", "Science", "English", "Attendance"]:
    students[col] = students[col].fillna(students[col].mean())

# ---------- Merge ----------
merged = pd.merge(students, departments, on="Branch")
print("Merged data (students + departments):\n",
      merged[["Name", "Branch", "HOD", "Block"]].head(8))

# ---------- Concatenate ----------
batch1 = students.iloc[:10]
batch2 = students.iloc[10:]
combined = pd.concat([batch1, batch2], ignore_index=True)
print("\nBatch 1 rows:", len(batch1), "| Batch 2 rows:", len(batch2))
print("Concatenated rows:", len(combined))

# ---------- GroupBy ----------
print("\nAverage Maths marks by Branch:\n",
      students.groupby("Branch")["Maths"].mean().round(2))
print("\nSeveral aggregates for Science by Branch:\n",
      students.groupby("Branch")["Science"].agg(["count", "sum", "mean", "min", "max"]).round(2))

# ---------- Pivot table ----------
pivot = pd.pivot_table(students, index="Branch", columns="Gender",
                       values="Maths", aggfunc="mean").round(2)
print("\nPivot table (average Maths by Branch and Gender):\n", pivot)
