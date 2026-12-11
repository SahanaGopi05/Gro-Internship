# Day 16 – Data Cleaning Notes

1. **Missing values:** Used `isna().sum()` to identify missing values in each column.
2. **Units:** Replaced missing units with the median using `fillna()`.
3. **Price:** Replaced missing prices with the median to ensure revenue calculations could be completed.
4. **Product:** Removed rows with missing product names using `dropna()`.
5. **Duplicates:** Removed duplicate records using `drop_duplicates()`.
6. **Date conversion:** Converted the date column into datetime format using `pd.to_datetime()`.
7. **Month and weekday:** Extracted month and weekday using the `.dt` accessor.
8. **Grouping:** Grouped sales by region and product to calculate total revenue, average units and number of sales.
9. **Merging:** Merged sales data with products.csv to include product category and cost.
10. **Profit:** Calculated profit by subtracting total product cost from revenue.
11. **Pivot table:** Summarised monthly revenue across different regions.
12. **Export:** Saved cleaned data, merged data, grouped summaries and pivot table into separate CSV files.

**Result:** The cleaned sales dataset contains no missing values.