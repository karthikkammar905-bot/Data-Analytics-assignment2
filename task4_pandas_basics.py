import pandas as pd

# Series
marks = pd.Series([78, 85, 62, 90], index=["Asha", "Rohit", "Priya", "Kiran"])
print("Pandas Series:\n", marks)

# DataFrame
data = {
    "Name": ["Asha", "Rohit", "Priya", "Kiran", "Neha"],
    "Branch": ["CSE", "IT", "ECE", "CSE", "IT"],
    "Marks": [78, 85, 62, 90, 71],
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)
print("\nColumn names:", list(df.columns))
print("Index:", df.index)

# Add a new column
df["Result"] = ["Pass" if m >= 65 else "Fail" for m in df["Marks"]]
print("\nUpdated DataFrame:\n", df)
