"""
02 - Seaborn Statistical Visualizations
Beautiful statistical plots with minimal code.
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="darkgrid", palette="muted")
plt.rcParams["figure.figsize"] = (10, 6)

# Create a realistic sample dataset
np.random.seed(42)
n = 200
df = pd.DataFrame({
    "region": np.random.choice(["North", "South", "East", "West"], n),
    "category": np.random.choice(["Electronics", "Clothing", "Home", "Sports"], n),
    "sales": np.random.normal(5000, 1500, n).clip(1000, 12000),
    "profit": np.random.normal(800, 300, n).clip(50, 2500),
    "customer_rating": np.random.uniform(2.5, 5.0, n).round(1),
})

# 1. Box plot
plt.figure()
sns.boxplot(data=df, x="region", y="sales", hue="region", palette="Set2", legend=False)
plt.title("Sales Distribution by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("02_boxplot.png", dpi=150, bbox_inches="tight")
plt.show()

# 2. Violin + Strip
plt.figure()
sns.violinplot(data=df, x="category", y="profit", inner=None, color=".8")
sns.stripplot(data=df, x="category", y="profit", size=4, alpha=0.6, palette="viridis")
plt.title("Profit Distribution by Category")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("02_violin.png", dpi=150, bbox_inches="tight")
plt.show()

# 3. Heatmap of correlations
corr = df[["sales", "profit", "customer_rating"]].corr()
plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", center=0, fmt=".2f", square=True)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("02_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()

# 4. Pairplot (quick overview)
sns.pairplot(df, hue="region", corner=True, plot_kws={"alpha": 0.6})
plt.suptitle("Pairwise Relationships", y=1.02)
plt.savefig("02_pairplot.png", dpi=150, bbox_inches="tight")
plt.show()

print("Seaborn examples completed.")
