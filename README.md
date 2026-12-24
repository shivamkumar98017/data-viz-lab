# Data Viz Lab

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="64">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="NumPy" width="64">\n  &nbsp;&nbsp;\n  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg" alt="Matplotlib" width="64">
</p>

<p align="center">
  <strong>A hands-on Python data-analysis workspace covering Pandas data preparation, GroupBy operations, and Matplotlib visualisation.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Scientific%20Python-013243?logo=numpy&logoColor=white" alt="NumPy">\n  <img src="https://img.shields.io/badge/Matplotlib-Data%20Visualization-11557C?logo=plotly&logoColor=white" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Google%20Colab-Compatible-F9AB00?logo=googlecolab&logoColor=white" alt="Google Colab">
</p>

---

## Overview

**Data Viz Lab** is a practical, notebook-based repository focused on preparing, exploring, grouping, summarising, and transforming data with Python and Pandas.

The repository follows a progressive learning path:

1. Understand foundational data concepts and the role of data visualisation.
2. Clean and standardise customer information using Pandas string operations and regular expressions.
3. Learn how `groupby()` divides records into groups and how aggregation functions summarise those groups.
4. Apply grouped analysis to student performance, retail sales, restaurant ratings, hospital billing, and employee data.
5. Use custom aggregation functions and `transform()` to bring group-level calculations back into the original DataFrame.\n6. Visualise data with Matplotlib using line plots, bar charts, and pie charts.\n7. Extend charting skills with histograms, multiple-line plots, chart styling, legends, grid lines, and axis limits.

The notebooks use small, self-contained example datasets so that each operation and its output can be inspected easily.

> **Repository scope:** The notebooks cover customer-data cleaning, Pandas GroupBy and aggregation, filtering, transformation, custom group-level analysis, and progressive Matplotlib visualisation from basic charts to chart customisation.

## Notebooks

This repository currently contains **7 Jupyter notebooks**. Open each notebook using the links below.

1. **[01 — Customer Data Cleaning and Analytics](./01_Customer_Data_Cleaning_and_Analytic.ipynb)**  
   Data types and visualisation fundamentals, customer-data inspection, text cleaning, phone-number cleanup, PIN-code extraction, email username/domain extraction, and filtering.

2. **[02 — Pandas GroupBy and Aggregation (0.1)](./02_Pandas_GroupBy_and_Aggregation_0.1.ipynb)**  
   Grouping records, iterating through groups, employee and department summaries, count versus size, missing-value behaviour, multi-column grouping, and multiple aggregations.

3. **[03 — Pandas GroupBy and Aggregation (0.2)](./03_Pandas_GroupBy_and_Aggregation_0_2.ipynb)**  
   Applied analysis of student performance, retail sales, restaurant ratings, hospital billing, and monthly salesperson performance.

4. **[04 — Pandas GroupBy, Aggregation and Transform](./04_Pandas_GroupBy_Aggregation_Transform.ipynb)**  
   Employee and department analysis, gender-wise salary comparisons, custom aggregation functions, percentage differences, identifying top-performing employees, and using `transform()` to add department-level statistics to original employee records.



5. **[05 — Pandas GroupBy, Filter, Transform and Apply](./05_Pandas_GroupBy_Filter_Transform_Apply.ipynb)**  
   Filtering complete groups using employee-count, average-salary, total-salary, and average-marks conditions; adding department employee counts with `transform()`; and using `apply()` with custom functions to identify the highest- and lowest-paid employees and calculate department scores.

6. **[06 — Matplotlib Data Visualization Basics](./06_Matplotlib_Data_Visualization_Basics.ipynb)**  
   Creating line plots for student marks and monthly sales, answering sales-trend questions, comparing product sales with a bar chart, and showing daily activity distribution with a pie chart and percentage labels.

7. **[07 — Matplotlib Charts and Customization](./07_Matplotlib_Charts_and_Customization.ipynb)**  
   Practising histograms, student-performance bar charts, weekly temperature line and bar charts, monthly-expense pie charts, sales-trend plots, custom colours, circular and diamond markers, solid and dashed line styles, multiple product-sales lines with legends, grid lines, and y-axis limits.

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

### 04 — Pandas GroupBy, Aggregation and Transform

This notebook builds on the earlier GroupBy exercises and focuses on more analytical questions using employee, department, gender, salary, performance, and experience data.

**Department and employee analysis**
- Calculating average, total, maximum, and minimum salary by department
- Counting employees in each department
- Comparing average salary and performance across departments
- Finding departments with better average work experience
- Identifying the highest salary and performance scores in each department
- Using `idxmax()` with `loc[]` to identify the employee who achieved the highest performance in each department

**Gender-wise and multi-column analysis**
- Counting male and female employees
- Comparing average salary by gender
- Comparing salary across Department and Gender combinations
- Calculating average salary and average performance for each department-gender group

**Aggregation and custom functions**
- Using named aggregation with `agg()` to create department-level reports
- Calculating salary differences between the highest- and lowest-paid employees in each department
- Defining a custom function for percentage difference between maximum and minimum marks
- Combining multiple summary calculations in a single grouped report

**Group-level calculations with transform**
- Understanding the difference between a grouped summary and a result aligned with the original rows
- Adding each employee's department average salary to the original DataFrame
- Adding total department salary beside every employee record
- Adding the department's maximum salary to each employee row
- Calculating each employee's salary difference from the department average
- Calculating how far each employee's salary is from the department's highest salary

### 05 — Pandas GroupBy, Filter, Transform and Apply

This notebook builds on the previous GroupBy exercises and introduces group-level filtering, row-aligned transformations, and custom functions applied to each group.

**Group-level filtering with `filter()`**
- Keeping departments with at least three employees
- Filtering departments where average salary is above ₹50,000
- Filtering departments where total salary is above ₹1,00,000
- Filtering student branches where average marks are above 75
- Understanding that `filter()` keeps or removes entire groups based on a condition

**Group-level transformation with `transform()`**
- Counting employees in each department
- Adding the department employee count to every employee's original row
- Understanding how transformed results stay aligned with the original DataFrame

**Custom group operations with `apply()`**
- Finding the highest-paid employee in each department
- Defining a custom function to return the lowest-paid employee in each department
- Calculating a department score from average salary and average performance
- Applying a custom function separately to each grouped DataFrame

### 06 — Matplotlib Data Visualization Basics\n\nThis notebook introduces practical chart creation with Matplotlib using small example datasets.\n\n**Basic calculations and line plots**\n- Calculating total, highest, lowest, and average student marks with Python's built-in functions\n- Creating a line plot of student marks with `plt.plot()`\n- Plotting monthly sales and displaying the chart with `plt.show()`\n- Answering questions about sales increases, decreases, and the month with the highest sales\n\n**Bar chart**\n- Comparing product-wise sales for Laptop, Mobile, Tablet, and Watch\n- Adding a chart title and axis labels with `plt.title()`, `plt.xlabel()`, and `plt.ylabel()`\n\n**Pie chart**\n- Visualising the daily distribution of activities such as study, sleep, sports, entertainment, and other activities\n- Displaying activity labels and percentage values with `autopct`\n\n### 07 — Matplotlib Charts and Customization

This notebook extends the previous Matplotlib exercises with additional chart types, practical datasets, and visual styling options.

**Histogram and student performance**
- Displaying the distribution of student marks with `plt.hist()`
- Calculating the highest and average student marks
- Comparing student marks with a bar chart

**Temperature and expense analysis**
- Calculating the highest, lowest, and average weekly temperatures
- Visualising weekly temperature data with line and bar charts
- Calculating total monthly expenses and identifying the highest expense category
- Showing expense proportions with a pie chart and percentage labels

**Sales trends and chart customisation**
- Plotting monthly sales trends and displaying grid lines
- Customising line colours, circular and diamond markers, and solid or dashed line styles
- Comparing laptop and mobile sales using multiple line plots, labels, and a legend
- Using `plt.grid()` to improve chart readability
- Adjusting the y-axis range with `plt.ylim()` and observing how axis limits affect visual interpretation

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
| `transform()` | Return group-level calculations aligned to original rows |\n| `filter()` | Keep or remove complete groups based on a condition |\n| `apply()` | Apply a custom function to each group |\n\n## Matplotlib Functions Practised\n\n| Function / parameter | Purpose |\n|:--|:--|\n| `plt.hist()` | Create a histogram to inspect a distribution |\n| `plt.plot()` | Create a line plot |\n| `plt.bar()` | Create a bar chart |\n| `plt.pie()` | Create a pie chart |\n| `plt.title()` | Add a chart title |\n| `plt.xlabel()` / `plt.ylabel()` | Label chart axes |\n| `plt.legend()` | Identify multiple plotted data series |\n| `plt.grid()` | Display chart grid lines |\n| `plt.ylim()` | Set the y-axis limits |\n| `plt.show()` | Display a chart |\n| `marker` / `linestyle` / `color` | Customise line appearance |\n\n## Example Code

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

### Add department-level statistics to employee records

```python
# Add each department's average salary to every employee row
df["Department_Average"] = (
    df.groupby("Department")["Salary"].transform("mean")
)

# Compare each employee's salary with the department average
df["Salary_Difference"] = (
    df["Salary"] - df["Department_Average"]
)
```

### Identify the highest-performing employee in each department

```python
top_performers = df.loc[
    df.groupby("Department")["Performance"].idxmax()
]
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
pip install pandas numpy matplotlib jupyter
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

You can also upload or open the notebooks in [Google Colab](https://colab.research.google.com/).

### 5. Work through the notebooks in order

Start with Notebook 01, then continue through Notebooks 02, 03, 04, 05, 06, and 07. Run cells in sequence, inspect the outputs, modify the example data, and try answering the exercises independently.

## Tools and Technologies

- **Python** — programming language used for the exercises
- **Pandas** — DataFrames, text processing, grouping, aggregation, and transformation
- **NumPy** — imported in selected notebooks as part of the Python data-analysis workflow\n- **Matplotlib** — creating line plots, bar charts, and pie charts
- **Jupyter Notebook** — interactive development environment
- **Google Colab** — cloud-based notebook environment

## Related Projects

- [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) — Pandas practice and exploratory data analysis
- [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) — numerical computing practice
- [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) — feature creation and data preparation exercises

## Learning Map

```mermaid
flowchart TD
    A["01 · Customer Data Cleaning"]
    B["02 · GroupBy & Aggregation"]
    C["03 · Applied Grouped Analysis"]
    D["04 · Aggregation & Transform"]
    E["05 · Filter, Transform & Apply"]
    F["06 · Matplotlib Visualization Basics"]
    G["07 · Matplotlib Charts & Customization"]

    A --> B --> C --> D --> E --> F --> G

    G --> H["Histogram"]
    G --> I["Line & Multiple-Line Plots"]
    G --> J["Bar & Pie Charts"]
    G --> K["Markers, Line Styles, Grid & Axis Limits"]
```

## What I Practised & Learned

I started with a customer dataset containing inconsistent names, phone-number formats, missing entries, and mixed-case customer types. I used Pandas string methods to standardise names and phone numbers, and regular expressions to extract six-digit PIN codes and split email addresses into usernames and domains. I then moved into GroupBy exercises using student, department, retail, restaurant, hospital-billing, salesperson, and employee examples. Finally, I used Matplotlib to plot student marks and monthly sales, compare product sales with a bar chart, and visualise daily activity distribution with a pie chart. In Notebook 07, I extended this practice with histograms, weekly temperature charts, monthly expense breakdowns, multiple-line product-sales comparisons, and chart customisation using colours, markers, line styles, legends, grid lines, and y-axis limits.

**What I understood:** Grouping and aggregation make it possible to turn detailed records into useful summaries. I also explored how multi-column grouping can reveal differences between categories, such as salary across departments and gender. The later exercises extend this idea with `transform()`, `filter()`, and `apply()`: I used `transform()` to add group-level values beside original records, `filter()` to retain groups that meet business conditions, and `apply()` to run custom employee-selection and department-scoring functions.

**What challenged me:** Choosing the right operation for the question. An aggregation produces a compact summary for each group, `transform()` returns values aligned with the original rows, `filter()` retains complete groups that satisfy a condition, and `apply()` supports custom group-level logic. The Matplotlib notebook extends the workflow from analysing data to communicating patterns visually through line, bar, and pie charts. Understanding this difference helps me compare individual records against group-level benchmarks without losing the original DataFrame structure.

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
