import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# ---------- students.csv (with some missing values) ----------
names = ["Asha","Rohit","Priya","Kiran","Arjun","Sneha","Vikram","Divya","Neha","Rahul",
         "Meera","Aman","Sanjay","Pooja","Karan","Anita","Isha","Manoj","Riya","Tarun"]
branches = ["CSE","IT","ECE","MECH"]
df = pd.DataFrame({
    "StudentID": range(101, 121),
    "Name": names,
    "Gender": ["F","M","F","M","M","F","M","F","F","M","F","M","M","F","M","F","F","M","F","M"],
    "Branch": [branches[i % 4] for i in range(20)],
    "Maths": rng.integers(45, 100, 20).astype(float),
    "Science": rng.integers(40, 100, 20).astype(float),
    "English": rng.integers(50, 100, 20).astype(float),
    "Attendance": rng.integers(60, 100, 20).astype(float),
})
for col, rows in {"Maths":[3,12], "Science":[7,15,18], "English":[5], "Attendance":[9,16]}.items():
    df.loc[rows, col] = np.nan
df.to_csv("students.csv", index=False)

# ---------- departments.csv ----------
pd.DataFrame({
    "Branch": ["CSE","IT","ECE","MECH"],
    "HOD": ["Dr. Sharma","Dr. Iyer","Dr. Reddy","Dr. Khan"],
    "Block": ["A","A","B","C"],
}).to_csv("departments.csv", index=False)

# ---------- sales_data.csv (mini project) ----------
n = 80
catalog = {"Laptop":("Electronics",55000), "Phone":("Electronics",22000), "Headphones":("Electronics",2500),
           "Office Chair":("Furniture",6500), "Desk":("Furniture",9000),
           "Notebook":("Stationery",60), "Pen Set":("Stationery",150)}
products = rng.choice(list(catalog), n)
sales = pd.DataFrame({
    "OrderID": range(1001, 1001 + n),
    "Date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D"),
    "Region": rng.choice(["North","South","East","West"], n),
    "Product": products,
    "Category": [catalog[p][0] for p in products],
    "Quantity": rng.integers(1, 8, n).astype(float),
    "UnitPrice": [catalog[p][1] for p in products],
    "Rating": rng.integers(1, 6, n).astype(float),
})
sales["Date"] = sales["Date"].dt.strftime("%Y-%m-%d")
sales = sales.sort_values("Date").reset_index(drop=True)
sales["OrderID"] = range(1001, 1001 + n)
sales.loc[[4, 17, 33, 52, 70], "Region"] = np.nan
sales.loc[[8, 25, 41, 60], "Quantity"] = np.nan
sales.loc[[2, 14, 29, 48, 66, 75], "Rating"] = np.nan
sales.to_csv("sales_data.csv", index=False)
print("datasets created")
