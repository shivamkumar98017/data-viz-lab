# Data Viz Lab

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="72">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="72">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="NumPy" width="72">
</p>

<p align="center">
  <strong>Hands-on practice in data preparation, Pandas GroupBy, named aggregation, and practical analysis of student, sales, restaurant, and healthcare datasets.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Tools-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Notebook-Google%20Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Google Colab">
</p>

---

> **Note:** This repository is part of a broader learning series. Some Python, NumPy, and Pandas fundamentals are covered in the related repositories, so this lab focuses on applying those concepts rather than repeating the same material.

## Overview

Data Viz Lab is a notebook-based workspace for practising data preparation and analysis with Python and Pandas. The notebooks use small, illustrative datasets to explore customer records, grouped summaries, and descriptive statistics.

The repository also introduces the purpose of data visualisation and common chart types. Its notebooks build from customer-data cleaning into Pandas grouping and aggregation, using practical, scenario-based exercises across multiple domains.

## Notebooks

| Notebook | Focus |
|:--|:--|
| [01_Customer_Data_Cleaning_and_Analytic.ipynb](./01_Customer_Data_Cleaning_and_Analytic.ipynb) | Data types and visualisation fundamentals, customer-data inspection, text cleaning, field extraction, and filtering |
| [02_Pandas_GroupBy_and_Aggregation_0.1.ipynb](./02_Pandas_GroupBy_and_Aggregation_0.1.ipynb) | Core GroupBy concepts, grouped summaries, aggregation functions, multi-column grouping, and named aggregation |
| [03_Pandas_GroupBy_and_Aggregation_0_2.ipynb](./03_Pandas_GroupBy_and_Aggregation_0_2.ipynb) | Applied GroupBy practice using student performance, city/category sales, restaurant ratings, hospital billing, and monthly salesperson sales datasets |

## What You'll Practise

### 1. Data Concepts and Customer Data Preparation

- Understanding datasets, features, records, and common data types
- Recognising numerical, categorical, date/time, and text data
- Understanding why data visualisation is useful
- Learning common chart purposes: line charts for trends, bar charts for comparisons, pie charts for contribution, and scatter plots for relationships
- Creating and inspecting Pandas DataFrames
- Removing unnecessary whitespace and standardising customer names
- Normalising phone-number strings by removing separators
- Extracting six-digit PIN codes from address text with regular expressions
- Extracting email usernames and domains
- Filtering records by email domain
- Checking text values without case sensitivity

### 2. Pandas GroupBy and Aggregation

- Creating groups with `groupby()`
- Understanding and iterating over grouped data
- Calculating group-wise averages with `mean()`
- Summarising salary and marks by department, branch, or city
- Calculating totals, counts, minimums, maximums, and medians
- Understanding the difference between `count()` and `size()`, including how missing values affect counts
- Counting unique values with `nunique()`
- Grouping by multiple columns, such as department and gender
- Resetting grouped indexes with `reset_index()`
- Performing multiple calculations with `agg()`
- Applying different aggregation functions to different columns
- Using named aggregation to create readable output column names
- Generating descriptive summaries with `describe()`

### 3. Applied GroupBy and Aggregation Practice

- Build branch-wise student reports with total students, average marks, attendance, and study hours
- Compare student performance by branch and gender
- Analyse city-wise sales, average order values, product-category revenue, and quantities sold
- Compare restaurant ratings across cities
- Summarise patient counts, total bills, and average bills by hospital department
- Analyse monthly salesperson performance and compare sales across periods

## Example Workflows

### Clean customer data

```python
# Standardise customer names
df["Name"] = df["Name"].str.strip().str.title()

# Normalise phone-number formatting
df["Phone"] = (
    df["Phone"]
    .str.replace("-", "", regex=False)
    .str.replace(" ", "", regex=False)
    .str.replace("_", "", regex=False)
)

# Extract email components
df["Username"] = df["Email"].str.extract(r"^([^@]+)@")
df["Email_Domain"] = df["Email"].str.extract(r"@(.+)$")
```

### Group and aggregate data

```python
# Average salary for each department
df.groupby("Department")["Salary"].mean()

# Multiple summary statistics for each department
df.groupby("Department")["Salary"].agg(
    ["mean", "min", "max", "sum", "count"]
).reset_index()

# Different aggregations for different columns
df.groupby("Branch").agg(
    Average_Marks=("Marks", "mean"),
    Highest_Marks=("Marks", "max"),
    Average_Attendance=("Attendance", "mean"),
    Total_Students=("Student", "count")
).reset_index()
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shivamkumar98017/data-viz-lab.git
cd data-viz-lab
```

### 2. Open a notebook

Open either notebook in Google Colab or Jupyter Notebook. Run the cells in order and inspect the outputs as you work through each example.

### 3. Install the core libraries (if needed)

```bash
pip install pandas numpy
```

### 4. Practise

Experiment with the sample records, change grouping columns, compare aggregation functions, and observe how the results change. Try applying the same operations to a dataset of your own.

## Tools and Technologies

- **Python** — core programming language
- **Pandas** — data manipulation, grouping, and aggregation
- **NumPy** — numerical computing
- **Jupyter Notebook / Google Colab** — interactive notebook environment

## Related Projects

- [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) — Pandas practice and exploratory data analysis
- [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) — numerical computing fundamentals
- [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) — derived features and statistical preparation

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

<p align="center"><sub>Built as a hands-on learning project. Feedback and suggestions are welcome.</sub></p>
