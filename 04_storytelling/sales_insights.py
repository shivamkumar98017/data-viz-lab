"""
04 - Data Storytelling Example
A mini end-to-end analysis: load → clean → visualize → insights.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sample data (or replace with your own CSV)
df = pd.read_csv("../datasets/sample_sales.csv")

print("=== Dataset Overview ===")
print(df.head())
print("\nShape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# Basic cleaning
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Key metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
avg_order = df["Sales"].mean()

print(f"\nTotal Sales   : ₹{total_sales:,.0f}")
print(f"Total Profit  : ₹{total_profit:,.0f}")
print(f"Avg Order Value: ₹{avg_order:,.0f}")

# Visualization 1: Monthly trend
monthly = df.groupby("Month")[["Sales", "Profit"]].sum().reset_index()

plt.figure(figsize=(11, 5))
plt.plot(monthly["Month"], monthly["Sales"], marker="o", label="Sales", color="#00C7B7", linewidth=2.5)
plt.plot(monthly["Month"], monthly["Profit"], marker="s", label="Profit", color="#FF6B6B", linewidth=2)
plt.title("Monthly Sales & Profit Trend", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("04_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

# Visualization 2: Category performance
cat = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(x=cat.values, y=cat.index, palette="viridis")
plt.title("Sales by Category")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig("04_category_sales.png", dpi=150, bbox_inches="tight")
plt.show()

# Visualization 3: Region heatmap style
pivot = df.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum")
plt.figure(figsize=(8, 5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Sales Heatmap: Region × Category")
plt.tight_layout()
plt.savefig("04_heatmap_region_category.png", dpi=150, bbox_inches="tight")
plt.show()

print("\n=== Key Insights ===")
print("1. Check which month had the highest sales growth.")
print("2. Identify the top performing category and region.")
print("3. Look for regions where profit margin is low despite high sales.")
print("\nStorytelling tip: Always pair a chart with 1-2 clear sentences of insight.")
