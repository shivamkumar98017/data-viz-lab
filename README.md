<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg" alt="Matplotlib" width="64">
</p>

<h1 align="center">Data Viz Lab</h1>

<p align="center">
  <b>Hands-on practice for Pandas data preparation, GroupBy analysis, and Matplotlib visualisation</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?logo=plotly&logoColor=white" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Level-Beginner%20to%20Intermediate-success" alt="Level">
</p>

---

### 📚 Recommended Learning Path

| Step | Repository | Focus |
|:----:|------------|-------|
| 01 | [Python Essentials](https://github.com/shivamkumar98017/Python-Essential) | Core Python fundamentals |
| 02 | [Python for AI/ML Foundations](https://github.com/shivamkumar98017/py-aiml-foundations) | Intermediate + Advanced Python |
| 03 | [SQL Practice](https://github.com/shivamkumar98017/SQL) | Analytical SQL queries |
| 04 | [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) | Numerical computing with NumPy |
| 05 | [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) | Data Analysis & Exploratory Data Analysis |
| **06** | **[Data Viz Lab](https://github.com/shivamkumar98017/data-viz-lab)** ← **You are here** | GroupBy analysis + Matplotlib visualisation |
| 07 | [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) | Creating features for ML |

> Complete **Pandas EDA Practice** first, then use this repository to strengthen GroupBy skills and data visualisation.

---

## Overview

This repository focuses on two practical skills used constantly in data work:

1. **Grouped analysis** with Pandas (`groupby`, `agg`, `transform`, `filter`, `apply`)
2. **Data visualisation** with Matplotlib (line, bar, pie, histogram, scatter, box plots + styling)

Notebooks use small, self-contained datasets so every operation and result can be inspected easily.

---

## Learning Objectives

After completing this repository, a learner will be able to:

- Clean and standardise text columns (names, phones, emails, PIN codes)
- Split data into groups and compute meaningful summaries
- Use `transform()`, `filter()`, and `apply()` for group-level logic
- Build clear line, bar, pie, histogram, scatter, and box plots
- Explore distributions, compare categories, and visualise relationships between variables
- Style charts with titles, labels, legends, markers, and grid lines

---

## Choosing the Right Chart

A useful chart depends on the question you want to answer. Use this guide to select a suitable visualisation for common data analysis requirements.

| Requirement | What are we trying to understand? | Chart |
|-------------|-----------------------------------|-------|
| Monthly revenue | Change over time | Line chart |
| Product sales | Category comparison | Bar chart |
| Revenue contribution | Proportions | Pie chart |
| Customer ages | Numerical distribution | Histogram |
| Price vs demand | Relationship between variables | Scatter plot |
| Employee salaries | Distribution and outliers | Box plot |

**Quick tip:** First identify the purpose of your analysis — trend, comparison, proportion, distribution, relationship, or outliers — then choose the chart that communicates it most clearly.

---

## Topics Covered

| # | Notebook | Focus |
|---|----------|-------|
| 01 | `01_Customer_Data_Cleaning_and_Analytic.ipynb` | Text cleaning, string ops, regex extraction |
| 02 | `02_Pandas_GroupBy_and_Aggregation_0.1.ipynb` | GroupBy fundamentals, multi-column grouping, `agg()` |
| 03 | `03_Pandas_GroupBy_and_Aggregation_0_2.ipynb` | Applied GroupBy (students, sales, hospital, restaurants) |
| 04 | `04_Pandas_GroupBy_Aggregation_Transform.ipynb` | Custom aggregations + `transform()` |
| 05 | `05_Pandas_GroupBy_Filter_Transform_Apply.ipynb` | `filter()`, `transform()`, `apply()` |
| 06 | `06_Matplotlib_Data_Visualization_Basics.ipynb` | Line, bar, and pie charts |
| 07 | `07_Matplotlib_Charts_and_Customization.ipynb` | Histograms, styling, multi-line plots, axis limits |
| 08 | `08_Matplotlib_Pie_Histogram_Scatter_Box_Plots.ipynb` | Pie charts, histograms, scatter plots, box plots, distributions, outliers |
| 09 | `09_Matplotlib_Applied_Visualization_and_Subplots.ipynb` | Applied charts for student marks, study hours, branch counts, monthly sales, employee distribution, and expenses; figure sizing and subplots |

---

## How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/shivamkumar98017/data-viz-lab.git
   cd data-viz-lab
   ```
2. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib jupyter
   ```
3. Open the notebooks **in sequence** using Jupyter Notebook or Google Colab.
4. Run every cell carefully and experiment by changing values.
5. Attempt the practice questions independently before reviewing solutions.

---

## Prerequisites

- Basic Python (variables, lists, functions, loops)
- Familiarity with Pandas DataFrames
- Jupyter Notebook / Google Colab

> Recommended: Complete **Pandas EDA Practice** first.

---

## Tech Stack

- **Python 3**
- **Pandas**
- **NumPy**
- **Matplotlib**
- **Jupyter Notebook / Google Colab**

---

## Why This Repository Matters

GroupBy and visualisation are two of the most used skills in real data analysis. This repository shows deliberate practice of both — from basic aggregation to custom group logic and clean charts.

A reviewer can clearly see:
- Structured progression from cleaning → GroupBy → visualisation
- Multiple applied datasets (students, sales, employees, hospital)
- Focus on both analysis and communication of results

---

## Learning Map

```mermaid
flowchart TD
 A["Customer Data Cleaning"] --> B["GroupBy Fundamentals"]
 B --> C["Applied Grouped Analysis"]
 C --> D["Transform & Custom Aggregations"]
 D --> E["Filter, Transform, Apply"]
 E --> F["Matplotlib Basics"]
 F --> G["Chart Customisation"]
 G --> H["Pie, Histogram, Scatter & Box Plots"]
 H --> I["Applied Visualisation, Figure Size & Subplots"]
```

---

## What I Practised & Learned

I practised cleaning customer text fields, extracting structured information from strings, and answering business-style questions with GroupBy. I also worked with `transform()` to add group-level statistics back to the original rows, and used Matplotlib to build and style basic charts.

**What I understood:** Grouping decides the *grain* of the answer. Aggregation answers a group-level question; `transform()` keeps the original row count while attaching group-level values. Charts communicate the same analysis more clearly when titles, labels, and simple styling are consistent. I also practised pie charts for category proportions, histograms for frequency distributions, scatter plots for relationships, and box plots for spread and outlier exploration.

**What challenged me:** Choosing the right grouping columns and deciding when to use `agg()` versus `transform()`. I also needed to verify chart axis ranges and labels so the visual matched the numbers.

In the latest applied visualisation practice, I created charts for student-wise marks, the relationship between study hours and marks, branch-wise student counts, monthly sales, department-wise employee distribution, and monthly expenses. I also explored how `figsize` changes chart dimensions and how `plt.subplots()` can place multiple charts in one figure.

---

## Author

<p align="center">
  <img src="https://avatars.githubusercontent.com/u/318993960?v=4" width="120" height="120" style="border-radius: 50%; border: 3px solid #e1e4e8;" alt="Shivam Kumar"/>
</p>

<p align="center">
  <b>Shivam Kumar</b><br>
  AI/ML Engineer • Cybersecurity Enthusiast<br>
  Motihari, Bihar
</p>

<p align="center">
  <a href="https://github.com/shivamkumar98017">GitHub</a> •
  <a href="https://www.instagram.com/shivamkumar98017/">Instagram</a> •
  <a href="https://www.linkedin.com/in/shivam-kumar-b24677431/">LinkedIn</a> •
  <a href="https://x.com/shivamk344007">X</a> •
  <a href="mailto:shivamk34442@gmail.com">Email</a>
</p>

---

## Related Repositories

- [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) — data cleaning & exploratory analysis
- [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) — numerical computing
- [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) — creating model-ready features
