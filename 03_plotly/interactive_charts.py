"""
03 - Plotly Interactive Charts
Hover, zoom, and beautiful interactive visualizations.
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

np.random.seed(42)

# Sample sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"]
df = pd.DataFrame({
    "Month": months * 3,
    "Region": ["North"] * 8 + ["South"] * 8 + ["West"] * 8,
    "Sales": np.random.randint(30, 95, 24),
    "Profit": np.random.randint(8, 35, 24),
})

# 1. Interactive Line Chart
fig = px.line(
    df,
    x="Month",
    y="Sales",
    color="Region",
    markers=True,
    title="Interactive Monthly Sales by Region",
    template="plotly_dark",
)
fig.update_layout(hovermode="x unified")
fig.write_html("03_line_interactive.html")
fig.show()

# 2. Interactive Bar Chart
fig = px.bar(
    df.groupby("Region", as_index=False)["Sales"].sum(),
    x="Region",
    y="Sales",
    color="Region",
    title="Total Sales by Region",
    template="plotly_dark",
    text_auto=True,
)
fig.write_html("03_bar_interactive.html")
fig.show()

# 3. Scatter with size & color
fig = px.scatter(
    df,
    x="Sales",
    y="Profit",
    color="Region",
    size="Sales",
    hover_data=["Month"],
    title="Sales vs Profit (Interactive)",
    template="plotly_dark",
)
fig.write_html("03_scatter_interactive.html")
fig.show()

# 4. Simple Dashboard-style combo
fig = go.Figure()

for region in df["Region"].unique():
    subset = df[df["Region"] == region]
    fig.add_trace(go.Scatter(
        x=subset["Month"],
        y=subset["Sales"],
        mode="lines+markers",
        name=f"{region} Sales",
    ))

fig.update_layout(
    title="Sales Trend Dashboard",
    template="plotly_dark",
    hovermode="x unified",
    xaxis_title="Month",
    yaxis_title="Sales",
)
fig.write_html("03_dashboard.html")
fig.show()

print("Plotly interactive charts created (HTML files saved).")
print("Open the .html files in any browser to explore interactivity.")
