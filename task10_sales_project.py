import numpy as np
import pandas as pd

# 1. Load the dataset
df = pd.read_csv("sales_data.csv")
print("=== 1. DATA LOADED ===")
print(df.head())

# 2. Inspect the data
print("\n=== 2. DATA INSPECTION ===")
print("Shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nSummary:\n", df.describe())

# 3. Missing values
print("\n=== 3. MISSING VALUES ===")
print("Missing before cleaning:\n", df.isnull().sum())

df["Region"] = df["Region"].fillna(df["Region"].mode()[0])     # most common region
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median().round())  # middle value, whole number
df["Rating"] = df["Rating"].fillna(df["Rating"].mean().round(1)) # average rating
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

# New column using NumPy and Pandas
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["OrderSize"] = np.where(df["Revenue"] >= 50000, "Large", "Regular")
print("\nMissing after cleaning:", df.isnull().sum().sum())

# 4. Selecting and filtering
print("\n=== 4. SELECTING AND FILTERING ===")
print(df[["OrderID", "Product", "Region", "Revenue"]].head())
big_electronics = df[(df["Category"] == "Electronics") & (df["Revenue"] > 100000)]
print("\nElectronics orders above 1,00,000:", len(big_electronics))
print(big_electronics[["OrderID", "Product", "Quantity", "Revenue"]])

# 5. Sorting
print("\n=== 5. SORTING ===")
print("Top 5 orders by revenue:\n",
      df.sort_values("Revenue", ascending=False)[["OrderID", "Product", "Region", "Revenue"]].head())

# 6. GroupBy analysis
print("\n=== 6. GROUPBY ANALYSIS ===")
by_region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
by_category = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
by_product = df.groupby("Product").agg(Orders=("OrderID", "count"),
                                       Units=("Quantity", "sum"),
                                       Revenue=("Revenue", "sum"),
                                       AvgRating=("Rating", "mean")).round(2)
print("Revenue by region:\n", by_region)
print("\nRevenue by category:\n", by_category)
print("\nProduct summary:\n", by_product.sort_values("Revenue", ascending=False))

# 7. Pivot table
print("\n=== 7. PIVOT TABLE ===")
pivot = pd.pivot_table(df, index="Region", columns="Category",
                       values="Revenue", aggfunc="sum", fill_value=0)
print(pivot)

monthly = df.groupby("Month")["Revenue"].sum()
month_order = ["January", "February", "March", "April", "May", "June"]
monthly = monthly.reindex(month_order)

# 8. Insights
print("\n=== 8. INSIGHTS ===")
print("Total revenue            :", int(df["Revenue"].sum()))
print("Average order value      :", int(df["Revenue"].mean()))
print("Best region              :", by_region.idxmax(), "-", int(by_region.max()))
print("Weakest region           :", by_region.idxmin(), "-", int(by_region.min()))
print("Top category             :", by_category.idxmax())
print("Best-selling product (revenue):", by_product["Revenue"].idxmax())
print("Most units sold          :", by_product["Units"].idxmax())
print("Best month               :", monthly.idxmax(), "-", int(monthly.max()))
print("Average rating           :", round(df["Rating"].mean(), 2))
print("Large orders (>=50,000)  :", (df["OrderSize"] == "Large").sum(), "of", len(df))

# 9. Export
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv with", df.shape[0], "rows")
