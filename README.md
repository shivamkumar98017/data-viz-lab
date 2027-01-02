<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="58">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="58">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg" alt="Matplotlib" width="58">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg" alt="Jupyter" width="58">
</p>

<h1 align="center">Data Viz Lab</h1>

<p align="center">
  <strong>A hands-on notebook collection for Pandas data preparation, grouped analysis, and data visualisation with Matplotlib.</strong>
</p>

<p align="center">
  <a href="https://github.com/shivamkumar98017/data-viz-lab"><img src="https://img.shields.io/badge/Project-Data%20Viz%20Lab-11557C" alt="Project"></a>
  <img src="https://img.shields.io/badge/Language-Python-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Library-Pandas-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Visualisation-Matplotlib-11557C" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Environment-Jupyter%20%7C%20Colab-F37626?logo=jupyter&logoColor=white" alt="Jupyter and Colab">
  <img src="https://img.shields.io/badge/Notebooks-09-informational" alt="Nine notebooks">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#learning-objectives">Objectives</a> •
  <a href="#notebook-roadmap">Notebook Roadmap</a> •
  <a href="#setup--usage">Setup</a> •
  <a href="#learning-map">Learning Map</a>
</p>

---

## Overview

**Data Viz Lab** is a practical learning repository built around Python-based data analysis and visualisation. It brings together exercises using **Pandas** and **Matplotlib**, progressing from customer-data cleaning and GroupBy operations to chart creation and applied visualisation.

The notebooks use small, directly understandable examples involving customers, students, sales, employees, and other category-based datasets. The focus is on writing and running code, inspecting its output, and understanding which operation or chart is appropriate for a particular question.

### Main learning areas

| Area | What is practised |
|---|---|
| Data preparation | Cleaning text fields and extracting structured values |
| Grouped analysis | Grouping records and calculating summaries |
| Group operations | Using `agg()`, `transform()`, `filter()`, and `apply()` |
| Visualisation | Creating line, bar, pie, histogram, scatter, and box plots |
| Chart presentation | Adding titles, labels, grids, figure dimensions, and subplots |

---

## Learning Objectives

By working through the notebooks, I am practising how to:

- Clean and standardise text-based data such as names, phone numbers, email addresses, and PIN codes.
- Extract useful information from strings using Pandas string operations and regular expressions.
- Group records by one or more columns and calculate meaningful summaries.
- Understand the difference between aggregation and row-preserving group transformations.
- Apply `agg()`, `transform()`, `filter()`, and `apply()` to grouped data.
- Create and interpret common Matplotlib charts.
- Compare categories, inspect distributions, and explore relationships between variables.
- Improve chart readability with titles, axis labels, grids, figure sizing, and multiple plots.

---

## Notebook Roadmap

The notebooks are arranged in a progressive order. Start with data cleaning, continue through Pandas GroupBy concepts, and then move into Matplotlib visualisation.

| No. | Notebook | Concepts and practice |
|:---:|---|---|
| 01 | [Customer Data Cleaning and Analysis](01_Customer_Data_Cleaning_and_Analytic.ipynb) | Text cleaning, Pandas string operations, and regular-expression extraction |
| 02 | [Pandas GroupBy and Aggregation — Part 1](02_Pandas_GroupBy_and_Aggregation_0.1.ipynb) | GroupBy fundamentals, grouping by multiple columns, and `agg()` |
| 03 | [Pandas GroupBy and Aggregation — Part 2](03_Pandas_GroupBy_and_Aggregation_0_2.ipynb) | Applied grouped analysis using student, sales, hospital, and restaurant examples |
| 04 | [GroupBy, Aggregation and Transform](04_Pandas_GroupBy_Aggregation_Transform.ipynb) | Custom aggregation and `transform()` |
| 05 | [GroupBy, Filter, Transform and Apply](05_Pandas_GroupBy_Filter_Transform_Apply.ipynb) | Group-level filtering, transformations, and custom apply operations |
| 06 | [Matplotlib Data Visualisation Basics](06_Matplotlib_Data_Visualization_Basics.ipynb) | Introduction to line, bar, and pie charts |
| 07 | [Matplotlib Charts and Customisation](07_Matplotlib_Charts_and_Customization.ipynb) | Histograms, multi-line charts, chart styling, and axis limits |
| 08 | [Matplotlib Pie, Histogram, Scatter and Box Plots](08_Matplotlib_Pie_Histogram_Scatter_Plots.ipynb) | Proportions, distributions, relationships, and spread/outlier visualisation |
| 09 | [Applied Visualisation and Subplots](09_Matplotlib_Applied_Visualization_and_Subplots.ipynb) | Student marks, study-hours vs marks, branch counts, monthly sales, employee distribution, monthly expenses, figure sizing, and subplots |

**Suggested sequence:** Complete notebooks 01–05 to build the Pandas foundation, then work through notebooks 06–09 to practise visualising data.

---

## Chart Selection Guide

Choosing a chart starts with identifying the question behind the data.

| Analysis question | Useful chart | Why it helps |
|---|---|---|
| How does a value change over time? | Line chart | Shows trends across an ordered sequence |
| How do categories compare? | Bar chart | Makes differences between categories easy to compare |
| How is a total divided into parts? | Pie chart | Displays proportions of a whole |
| How are numerical values distributed? | Histogram | Shows frequencies across value ranges |
| Are two numerical variables related? | Scatter plot | Shows patterns and possible relationships |
| How spread out are values, and are there outliers? | Box plot | Summarises spread and highlights potential outliers |

> **My approach:** Identify whether the task is about a trend, comparison, proportion, distribution, relationship, or spread before selecting a chart.

---

## Pyplot vs Object-Oriented Approach

Matplotlib supports both the Pyplot interface and the object-oriented interface. The table below shows the equivalent commands used for common plotting tasks.

| Pyplot Approach | Object-Oriented Approach |
|---|---|
| `plt.plot()` | `ax.plot()` |
| `plt.title()` | `ax.set_title()` |
| `plt.xlabel()` | `ax.set_xlabel()` |
| `plt.ylabel()` | `ax.set_ylabel()` |
| `plt.grid()` | `ax.grid()` |


## Matplotlib Marker Reference

Markers control the shape used to represent individual data points in a plot.

| Marker | Meaning |
|:---:|---|
| `o` | Circle |
| `s` | Square |
| `^` | Triangle |
| `*` | Star |
| `D` | Diamond |
| `x` | Cross |

---

## Setup & Usage

You can run these notebooks locally with Jupyter or in Google Colab.

### 1. Clone the repository

```bash
git clone https://github.com/shivamkumar98017/data-viz-lab.git
cd data-viz-lab
```

### 2. Install the required libraries

```bash
python -m pip install pandas numpy matplotlib jupyter
```

### 3. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open a notebook from the browser interface and run its cells in order.

### 4. Use Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Select **File → Open notebook → GitHub**.
3. Enter the repository URL: `https://github.com/shivamkumar98017/data-viz-lab`.
4. Select the notebook you want to practise.

### 5. Practise actively

- Run the cells and inspect the output.
- Change sample values and observe how the result changes.
- Try to answer the notebook's questions before checking the output.
- Add your own examples when you understand a concept.

---

## Prerequisites

A learner will find the notebooks easier with:

- Basic Python knowledge: variables, lists, loops, and functions.
- Basic understanding of Pandas Series and DataFrames.
- Familiarity with running code in Jupyter Notebook or Google Colab.

**Recommended preparation:** [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice).

---

## Tools & Libraries

| Tool / Library | Role in this repository |
|---|---|
| [Python](https://www.python.org/) | Main programming language |
| [Pandas](https://pandas.pydata.org/) | Data cleaning and grouped analysis |
| [NumPy](https://numpy.org/) | Numerical Python library used in the environment |
| [Matplotlib](https://matplotlib.org/) | Creating and customising charts |
| [Jupyter Notebook](https://jupyter.org/) | Interactive notebook environment |
| [Google Colab](https://colab.research.google.com/) | Browser-based notebook environment |

---

## Learning Map

The repository follows this learning progression:

```mermaid
flowchart TB
    subgraph ROW1["Line 1 — Pandas"]
        direction LR
        A["01 · Customer Data Cleaning"] --> B["02 · GroupBy Fundamentals"]
        B --> C["03 · Applied Grouped Analysis"]
        C --> D["04 · Aggregation and Transform"]
        D --> E["05 · Filter, Transform and Apply"]
    end

    subgraph ROW2["Line 2 — Matplotlib"]
        direction RL
        F["06 · Matplotlib Basics"] --> G["07 · Charts and Customisation"]
        G --> H["08 · Pie, Histogram, Scatter and Box Plots"]
        H --> I["09 · Applied Charts, Figure Size and Subplots"]
    end

    E --> F
```

---

## Practice Reflection

This repository documents my hands-on practice as I build a stronger foundation in data analysis and visualisation.

### What I practised

I started with customer-data preparation and worked on extracting and standardising information from text fields. After that, I practised grouping records and calculating summaries with Pandas. I explored how `agg()`, `transform()`, `filter()`, and `apply()` behave in different group-analysis situations.

In the Matplotlib notebooks, I moved from basic line, bar, and pie charts to histograms, scatter plots, and box plots. The applied exercises use examples such as student-wise marks, study hours and marks, branch-wise student counts, monthly sales, department-wise employee distribution, and monthly expenses.

### What I understood

- Grouping determines how records are organised for an analysis.
- Aggregation produces summary results for groups, while `transform()` returns values aligned with the original rows.
- Different charts answer different questions; selecting a chart should depend on the type of comparison or pattern being investigated.
- Titles, axis labels, grids, and appropriate figure dimensions make a chart easier to interpret.
- `plt.subplots()` helps arrange multiple plots within a single figure.

### What I am continuing to improve

I am working on becoming more confident in choosing the right GroupBy operation, interpreting chart outputs, and presenting results clearly. I use these notebooks as a practice record and revisit examples by changing the data and testing the results.

---

## Author

<p align="center">
  <img src="https://avatars.githubusercontent.com/u/318993960?v=4" width="120" height="120" alt="Shivam Kumar">
</p>

<p align="center">
  <strong>Shivam Kumar</strong><br>
  AI/ML and Cybersecurity Enthusiast
</p>

<p align="center">
  <a href="https://github.com/shivamkumar98017">GitHub</a> •
  <a href="https://www.linkedin.com/in/shivam-kumar-b24677431/">LinkedIn</a> •
  <a href="https://www.instagram.com/shivamkumar98017/">Instagram</a> •
  <a href="https://x.com/shivamk344007">X</a>
</p>

---

## Related Repositories

| Repository | What you can explore |
|---|---|
| [Python Essentials](https://github.com/shivamkumar98017/Python-Essential) | Core Python practice |
| [Python for AI/ML Foundations](https://github.com/shivamkumar98017/py-aiml-foundations) | Python concepts for AI/ML learning |
| [SQL Practice](https://github.com/shivamkumar98017/SQL) | SQL query practice |
| [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) | Numerical computing |
| [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) | Pandas data analysis and exploratory analysis |
| [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) | Feature preparation for machine learning |

---

<p align="center">
  <sub>Built through consistent practice, experimentation, and learning with Python.</sub>
</p>
