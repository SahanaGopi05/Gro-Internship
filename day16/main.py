
import pandas as pd

# TASK 1: Handle missing values
# Load Day 15 sales data
df = pd.read_csv("../day15/sales.csv")

print("--- MISSING VALUES BEFORE CLEANING ---")
print(df.isna().sum())

# Fill missing units with median
median_units = df["units"].median()
df["units"] = df["units"].fillna(median_units)

# Fill missing prices with median
median_price = df["price"].median()
df["price"] = df["price"].fillna(median_price)

# Drop rows where product is missing
df = df.dropna(subset=["product"])

print("\n--- MISSING VALUES AFTER CLEANING ---")
print(df.isna().sum())


# TASK 2: Remove duplicates and handle dates

# Remove duplicate rows
df = df.drop_duplicates()

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Add month and weekday columns
df["month"] = df["date"].dt.month
df["weekday"] = df["date"].dt.day_name()

print("\n--- CLEANED DATA ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)


# TASK 3: Group by region and product

# Calculate revenue
df["revenue"] = df["units"] * df["price"]

# Group and aggregate sales data
summary = df.groupby(["region", "product"]).agg(
    total_revenue=("revenue", "sum"),
    average_units=("units", "mean"),
    number_of_sales=("product", "count")
).reset_index()

print("\n--- REGION AND PRODUCT SUMMARY ---")
print(summary)


# TASK 4: Merge products data and calculate profit

# Load product details
products_df = pd.read_csv("products.csv")

# Merge sales data with product details
merged_df = pd.merge(
    df,
    products_df,
    on="product",
    how="left"
)

# Calculate profit per sale
merged_df["profit"] = (
    merged_df["revenue"] - (merged_df["units"] * merged_df["cost"])
)

print("\n--- MERGED SALES WITH PROFIT ---")
print(merged_df.head(10))


# TASK 5: Create pivot table

pivot = merged_df.pivot_table(
    values="revenue",
    index="month",
    columns="region",
    aggfunc="sum",
    fill_value=0
)

print("\n--- MONTHLY REVENUE BY REGION ---")
print(pivot)


# TASK 6: Save cleaned data and summaries

# Save cleaned sales data
df.to_csv("cleaned_sales.csv", index=False)

# Save merged sales data with profit
merged_df.to_csv("merged_sales.csv", index=False)

# Save grouped summary
summary.to_csv("sales_summary.csv", index=False)

# Save pivot table
pivot.to_csv("monthly_revenue_summary.csv")

print("\n--- FILES SAVED SUCCESSFULLY ---")
print("1. cleaned_sales.csv")
print("2. merged_sales.csv")
print("3. sales_summary.csv")
print("4. monthly_revenue_summary.csv")

# Final missing-value check
print("\n--- FINAL DATA VALIDATION ---")
print("Missing values in cleaned data:")
print(df.isna().sum())

if df.isna().sum().sum() == 0:
    print("\nSUCCESS: Cleaned data contains no missing values!")
else:
    print("\nWARNING: Some missing values still exist.")
