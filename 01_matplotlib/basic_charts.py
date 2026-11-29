"""
01 - Matplotlib Basics
Clean, modern foundational charts.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Modern style
plt.style.use("seaborn-v0_8-darkgrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["font.size"] = 11
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.labelsize"] = 12

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [42, 55, 48, 67, 73, 81]
profit = [12, 18, 15, 22, 25, 29]

# 1. Line Chart
fig, ax = plt.subplots()
ax.plot(months, sales, marker="o", linewidth=2.5, color="#00C7B7", label="Sales")
ax.plot(months, profit, marker="s", linewidth=2, color="#FF6B6B", label="Profit")
ax.set_title("Monthly Sales vs Profit")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (in thousands)")
ax.legend()
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("01_line_chart.png", dpi=150, bbox_inches="tight")
plt.show()

# 2. Bar Chart
fig, ax = plt.subplots()
bars = ax.bar(months, sales, color="#4ECDC4", edgecolor="white", linewidth=0.7)
ax.set_title("Monthly Sales")
ax.set_ylabel("Sales (in thousands)")
ax.bar_label(bars, padding=3)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("01_bar_chart.png", dpi=150, bbox_inches="tight")
plt.show()

# 3. Scatter + Trend
np.random.seed(42)
x = np.random.rand(60) * 100
y = 2.5 * x + np.random.randn(60) * 30 + 20

fig, ax = plt.subplots()
ax.scatter(x, y, c="#45B7D1", alpha=0.7, s=60, edgecolors="white")
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
ax.plot(np.sort(x), p(np.sort(x)), color="#FF6B6B", linewidth=2, label="Trend")
ax.set_title("Sales vs Marketing Spend")
ax.set_xlabel("Marketing Spend")
ax.set_ylabel("Sales")
ax.legend()
plt.tight_layout()
plt.savefig("01_scatter.png", dpi=150, bbox_inches="tight")
plt.show()

print("Matplotlib examples completed. Charts saved as PNG.")
