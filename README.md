# Data Viz Lab

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="NumPy" width="64">
</p>

<p align="center">
  <strong>A hands-on Python and Pandas workspace for data preparation, grouping, aggregation, and practical data analysis.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Scientific%20Python-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Google%20Colab-Compatible-F9AB00?logo=googlecolab&logoColor=white" alt="Google Colab">
</p>

---

## Overview

**Data Viz Lab** is a practical notebook-based repository focused on preparing, exploring, grouping, and summarising data with Python and Pandas.

The repository follows a progressive sequence:

1. Understand basic data concepts and the role of data visualisation.
2. Clean and standardise customer information using Pandas string operations and regular expressions.
3. Learn how `groupby()` divides records into groups and how aggregation functions summarise those groups.
4. Apply grouped analysis to student performance, employee salaries, sales, restaurant ratings, hospital billing, and salesperson performance.

The notebooks use small, self-contained example datasets so that each operation and its output can be inspected easily.

> **Repository scope:** The current notebooks cover data concepts, customer-data cleaning, GroupBy, and aggregation. Chart types are introduced conceptually in Notebook 01; dedicated chart-building and plotting exercises can be added in a future update.

## Notebooks

This repository currently contains **3 Jupyter notebooks**. Open each notebook using the links below.

1. **[01 — Customer Data Cleaning and Analytics](./01_Customer_Data_Cleaning_and_Analytic.ipynb)**  
   Data types and visualisation fundamentals, customer-data inspection, text cleaning, phone-number cleanup, PIN-code extraction, email username/domain extraction, and filtering.

2. **[02 — Pandas GroupBy and Aggregation (0.1)](./02_Pandas_GroupBy_and_Aggregation_0.1.ipynb)**  
   Grouping records, iterating through groups, employee and department summaries, count versus size, missing-value behaviour, multi-column grouping, and multiple aggregations.

3. **[03 — Pandas GroupBy and Aggregation (0.2)](./03_Pandas_GroupBy_and_Aggregation_0_2.ipynb)**  
   Applied analysis of student performance, retail sales, restaurant ratings, hospital billing, and monthly salesperson performance.

All three notebook links above match the files present in the repository root.

## Learning Roadmap

### 01 — Customer Data Cleaning and Analytics

This notebook introduces foundational data terminology and demonstrates practical data preparation with a customer dataset.

**Concepts covered**
- Dataset, features (columns), and records (rows)
- Numerical, categorical, date/time, and text data
- Why data visualisation helps identify patterns and trends
- Common chart purposes:
  - Line chart — trends over time
  - Bar chart — category comparisons
  - Pie chart — contribution or proportions
  - Scatter plot — relationships between variables

**Pandas practice**
- Creating a DataFrame from a Python dictionary
- Inspecting customer records
- Cleaning names with `str.strip()` and `str.title()`
- Standardising phone numbers by removing hyphens, spaces, and underscores
- Extracting six-digit PIN codes from address strings with `str.extract()` and a regular expression
- Extracting email usernames and domains
- Filtering customers by email domain
- Applying string operations to selected columns
- Searching text with `str.contains()`, including case-insensitive matching
- Working with missing values in text columns

### 02 — Pandas GroupBy and Aggregation (0.1)

This notebook develops the core idea of splitting data into groups and calculating summaries for each group.

**GroupBy fundamentals**
- Creating grouped objects with `groupby()`
- Selecting a column from grouped data
- Calculating average marks by student branch
- Iterating through groups and inspecting each group's records

**Employee and department analysis**
- Department-wise average salary
- Department-wise total salary
- Counting available salary records
- Finding minimum and maximum values by department

**Counts and missing values**
- Comparing `count()` with `size`
- Understanding that `count()` excludes missing values in the selected column, while `size` counts rows in each group

**Multi-column grouping**
- Grouping by Department and Gender
- Calculating group-wise mean, sum, maximum, and count
- Understanding how changing the order of grouping columns changes the grouping hierarchy
- Converting grouped results into regular DataFrames with `reset_index()`

**Multiple aggregations**
- Using `agg()` with functions such as `mean`, `sum`, `count`, `max`, and `min`
- Producing several summary statistics in one operation
- Generating descriptive statistics with `describe()`
- Aggregating multiple columns, including Marks and Attendance
- Using named aggregation to create readable output column names

### 03 — Pandas GroupBy and Aggregation (0.2)

This notebook extends the previous concepts through practical, question-driven exercises using different business and operational scenarios.

**A. Student performance analysis**
- Average marks by branch
- Number of students in each branch
- Highest and lowest marks by branch
- Average attendance by branch
- Average study hours by branch
- Identifying the branch with the highest average study hours
- Comparing average marks by branch and gender
- Creating a branch-wise report containing student count, average marks, average attendance, and average study hours
- Applying rounding to make summary reports easier to read

**B. Retail sales analysis**
- Total sales by city
- Average order value by city
- Total sales by product category
- Total quantity sold by category
- Counting category records with `value_counts()`
- Analysing sales by a combination of city and product category

**C. Restaurant rating analysis**
- Calculating average restaurant ratings by city
- Identifying the restaurant with the highest rating
- Using grouped results to compare locations

**D. Hospital department billing analysis**
- Counting patients by department
- Calculating total bill value by department
- Calculating average bill value by department
- Building a department-level summary with named aggregation

**E. Monthly salesperson performance**
- Grouping sales by salesperson and month
- Comparing monthly sales across salespeople
- Calculating each salesperson's combined sales
- Answering specific business questions, such as the highest January seller and an individual's February sales

## Core Pandas Methods Practised

| Method / operation | Purpose |
|:--|:--|
| `pd.DataFrame()` | Create tabular data |
| `groupby()` | Split records into groups |
| `mean()` | Calculate averages |
| `sum()` | Calculate totals |
| `count()` | Count non-missing values |
| `size` | Count rows, including rows with missing values |
| `min()` / `max()` | Find minimum and maximum values |
| `median()` | Calculate the median |
| `nunique()` | Count distinct values |
| `value_counts()` | Count occurrences of values |
| `agg()` | Apply one or more aggregation functions |
| `describe()` | Generate descriptive statistics |
| `reset_index()` | Convert grouped index levels into columns |
| `round()` | Round numeric results |
| `str.strip()` / `str.title()` | Clean and standardise text |
| `str.replace()` | Replace unwanted characters |
| `str.extract()` | Extract text using regular expressions |
| `str.contains()` | Check whether text contains a pattern |

## Example Code

### Clean customer text and extract email information

```python
# Standardise customer names
df["Name"] = df["Name"].str.strip().str.title()

# Remove common separators from phone numbers
df["Phone"] = (
    df["Phone"]
    .str.replace("-", "", regex=False)
    .str.replace(" ", "", regex=False)
    .str.replace("_", "", regex=False)
)

# Extract email username and domain
df["Username"] = df["Email"].str.extract(r"^([^@]+)@")
df["Email_Domain"] = df["Email"].str.extract(r"@(.+)$")
```

### Create a branch-wise student summary

```python
report = df.groupby("Branch").agg(
    Total_Students=("Student_ID", "count"),
    Average_Marks=("Marks", "mean"),
    Average_Attendance=("Attendance", "mean"),
    Average_Study_Hours=("Study_Hours", "mean")
).round(2).reset_index()
```

### Analyse sales by city and category

```python
city_category_sales = (
    df.groupby(["City", "Category"])["Sales"]
      .sum()
      .reset_index()
)
```

### Summarise hospital billing by department

```python
department_report = df.groupby("Department").agg(
    Total_Patients=("Patient_ID", "count"),
    Total_Bill=("Bill", "sum"),
    Average_Bill=("Bill", "mean")
).reset_index()
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shivamkumar98017/data-viz-lab.git
cd data-viz-lab
```

### 2. Create and activate a virtual environment (optional)

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install pandas numpy jupyter
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

You can also upload or open the notebooks in [Google Colab](https://colab.research.google.com/).

### 5. Work through the notebooks in order

Start with Notebook 01, then continue to Notebooks 02 and 03. Run cells in sequence, inspect the outputs, modify the example data, and try answering the exercises independently.

## Tools and Technologies

- **Python** — programming language used for the exercises
- **Pandas** — DataFrames, text processing, grouping, and aggregation
- **NumPy** — imported in selected notebooks as part of the Python data-analysis workflow
- **Jupyter Notebook** — interactive development environment
- **Google Colab** — cloud-based notebook environment

## Related Projects

- [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) — Pandas practice and exploratory data analysis
- [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) — numerical computing practice
- [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) — feature creation and data preparation exercises

## Learning Map

```mermaid
flowchart TD
 A["Data Concepts"] --> B["Customer Data Inspection"]
 B --> C["Text Cleaning & Regex"]
 C --> D["GroupBy Fundamentals"]
 D --> E["Aggregation & Multi-Column Groups"]
 E --> F["Applied Analysis"]
 F --> G["Visualisation Concepts"]
```

## What I Practised & Learned

I started with a customer dataset containing inconsistent names, phone-number formats, missing entries, and mixed-case customer types. I used Pandas string methods to standardise names and phone numbers, and regular expressions to extract six-digit PIN codes and split email addresses into usernames and domains. I then moved into GroupBy exercises using student, department, retail, restaurant, hospital-billing, and salesperson examples.

**What I understood:** Text cleaning is often a prerequisite for reliable analysis. Values that look different—such as `regular`, `Regular`, and `REGULAR`—may represent the same category, but a grouping operation will treat them as different strings unless they are standardised. I also compared `count()` with `size()` and saw why missing values matter: `count()` excludes nulls in the selected column, while `size()` counts rows in each group.

**What challenged me:** Understanding what each grouped result actually counts. A summary can look neat while answering the wrong question if I choose the wrong column or ignore missing values. The notebooks introduce chart purposes—trends, comparisons, contribution, and relationships—but do not yet build a full visualisation workflow. That is a clear next area to practise.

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
