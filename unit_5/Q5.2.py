import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create 12-month dataset
months = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

data = {
    "Month": months,
    "Revenue": [
        50000, 55000, 60000, 58000,
        65000, 70000, 68000, 75000,
        80000, 85000, 90000, 95000
    ],

    "Expenses": [
        30000, 32000, 35000, 34000,
        37000, 40000, 39000, 42000,
        45000, 47000, 50000, 52000
    ],

    "Ad_Spend": [
        5000, 5500, 6000, 5800,
        6500, 7000, 6800, 7500,
        8000, 8500, 9000, 9500
    ]
}

df = pd.DataFrame(data)

# 2. Calculate profit
df["Profit"] = df["Revenue"] - df["Expenses"]

print("BUSINESS DATA")
print(df)

# 3. Product category sales
categories = ["Electronics", "Clothing", "Food", "Furniture"]

category_sales = [120000, 90000, 70000, 50000]

# 4. Order value distribution
np.random.seed(10)

order_values = np.random.randint(500, 10000, 100)

# 5. Create 2 x 2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fig.suptitle(
    "Executive Business Analytics Dashboard",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Line Plot - Revenue vs Expenses
axes[0, 0].plot(
    df["Month"],
    df["Revenue"],
    marker="o",
    color="blue",
    label="Revenue"
)

axes[0, 0].plot(
    df["Month"],
    df["Expenses"],
    marker="s",
    color="red",
    label="Expenses"
)

axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Amount (₹)")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

# Chart 2: Scatter Plot - Ad Spend vs Profit
axes[0, 1].scatter(
    df["Ad_Spend"],
    df["Profit"],
    color="green",
    s=80,
    label="Monthly Profit"
)

axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend (₹)")
axes[0, 1].set_ylabel("Profit (₹)")
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.5)

# Chart 3: Bar Chart - Category-wise Sales
axes[1, 0].bar(
    categories,
    category_sales,
    color=["orange", "skyblue", "green", "violet"],
    label="Category Sales"
)

axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_xlabel("Product Categories")
axes[1, 0].set_ylabel("Sales (₹)")
axes[1, 0].legend()
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

# Chart 4: Histogram - Order Value Distribution
axes[1, 1].hist(
    order_values,
    bins=10,
    color="purple",
    edgecolor="black",
    label="Order Values"
)

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value (₹)")
axes[1, 1].set_ylabel("Number of Orders")
axes[1, 1].legend()
axes[1, 1].grid(axis="y", alpha=0.5)

# 6. Formatting and saving
plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig(
    "dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nBusiness Dashboard Saved Successfully!")