import numpy as np

# 1. Generate a 30-day dataset for 4 stores
np.random.seed(10)

data = np.random.randint(100, 1000, 120)
sales = data.reshape(30, 4)

print("30-Day Sales Dataset:")
print(sales)

# 2. Create weekly view (3 weeks of 10 days each)
weekly_view = sales.reshape(3, 10, 4)

print("\nWeekly View:")
print(weekly_view)

# 3. Row-wise statistics (each day)
print("\nDaily Statistics:")
print("Daily Sum:", np.sum(sales, axis=1))
print("Daily Mean:", np.mean(sales, axis=1))
print("Daily Standard Deviation:", np.std(sales, axis=1))
print("Highest Store Index Each Day:", np.argmax(sales, axis=1))

# 4. Column-wise statistics (each store)
print("\nStore-wise Statistics:")
print("Store Total:", np.sum(sales, axis=0))
print("Store Mean:", np.mean(sales, axis=0))
print("Store Standard Deviation:", np.std(sales, axis=0))
print("Highest Sales Day for Each Store:", np.argmax(sales, axis=0))

# 5. Extract specific week and store
print("\nFirst Week Data:")
print(weekly_view[0])

print("\nStore 2 Sales for All 30 Days:")
print(sales[:, 1])

# 6. Boolean indexing: find outliers above 90th percentile
threshold = np.percentile(sales, 90)
outliers = sales[sales > threshold]

print("\n90th Percentile:", threshold)
print("Outlier Values:", outliers)

# 7. Broadcasting: calculate percentage share of each store per day
daily_total = np.sum(sales, axis=1, keepdims=True)

percentage_share = (sales / daily_total) * 100

print("\nPercentage Share of Each Store:")
print(np.round(percentage_share, 2))

# Apply 5% tax using broadcasting
taxed_sales = sales * 1.05

print("\nSales After 5% Tax:")
print(np.round(taxed_sales, 2))

# 8. Replace invalid values using masked medians
sales_with_invalid = sales.astype(float).copy()

sales_with_invalid[0, 0] = np.nan
sales_with_invalid[5, 2] = np.nan
sales_with_invalid[10, 1] = np.nan

print("\nDataset with Invalid Values:")
print(sales_with_invalid)

# Calculate median ignoring invalid values
masked_median = np.nanmedian(sales_with_invalid)

# Replace NaN values with median
sales_with_invalid = np.where(
    np.isnan(sales_with_invalid),
    masked_median,
    sales_with_invalid
)

print("\nDataset After Replacing Invalid Values:")
print(sales_with_invalid)

print("\nProgram Completed Successfully!")