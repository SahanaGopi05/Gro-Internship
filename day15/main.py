import pandas as pd

# Load the CSV file
df = pd.read_csv("sales.csv")

# Display first 5 rows
print("\n--- HEAD ---")
print(df.head())

# Display dataset information
print("\n--- INFO ---")
print(df.info())

# Display statistical summary
print("\n--- DESCRIBE ---")
print(df.describe())

# Display number of rows and columns
print("\n--- SHAPE ---")
print(df.shape)

# Select one column
print("\n--- PRODUCT COLUMN ---")
print(df["product"])

# Select multiple columns
print("\n--- PRODUCT AND PRICE ---")
print(df[["product", "price"]])

# Select rows by position using iloc
print("\n--- FIRST 5 ROWS ---")
print(df.iloc[0:5])

# Select rows by condition using loc
print("\n--- CHENNAI SALES ---")
print(df.loc[df["region"] == "Chennai"])

# 1. Sales in Chennai
print("\n--- CHENNAI SALES ---")
print(df.loc[df["region"] == "Chennai"])

# 2. Sales with more than 10 units
print("\n--- SALES WITH MORE THAN 10 UNITS ---")
print(df.loc[df["units"] > 10])

# 3. Chennai sales with more than 10 units (AND)
print("\n--- CHENNAI SALES WITH MORE THAN 10 UNITS ---")
print(df.loc[(df["region"] == "Chennai") & (df["units"] > 10)])

# 4. Sales from Chennai OR Delhi
print("\n--- CHENNAI OR DELHI SALES ---")
print(df.loc[(df["region"] == "Chennai") | (df["region"] == "Delhi")])

# Calculate revenue
df["revenue"] = df["units"] * df["price"]

# Sort sales by revenue (highest to lowest)
sorted_sales = df.sort_values(by="revenue", ascending=False)

print("\n--- TOP 10 SALES BY REVENUE ---")
print(sorted_sales.head(10))

# Top 5 sales by revenue
print("\n--- TOP 5 SALES ---")
print(sorted_sales.head(5))

# Count sales records for each product
print("\n--- PRODUCT COUNT ---")
print(df["product"].value_counts())

# Calculate average price
print("\n--- AVERAGE PRICE ---")
print(df["price"].mean())