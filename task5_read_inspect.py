import pandas as pd

df = pd.read_csv("students.csv")

print("First 5 rows:\n", df.head())
print("\nLast 5 rows:\n", df.tail())
print("\nRows and columns:", df.shape)
print("Number of rows   :", df.shape[0])
print("Number of columns:", df.shape[1])
print("\nColumn names:", list(df.columns))
print("\nData types:\n", df.dtypes)
print("\nInfo:")
df.info()
print("\nDescribe:\n", df.describe())
