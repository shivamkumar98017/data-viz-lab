# Data Viz Lab

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="72">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" width="72">
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="NumPy" width="72">
</p>

<p align="center">
  <strong>Hands-on practice in customer-data cleaning, text standardisation, and introductory data analysis.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Tools-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Notebook-Google%20Colab-F9AB00?logo=googlecolab&logoColor=white" alt="Google Colab">
</p>

---

> **Note:** Some concepts that are intentionally not covered in this repository are explained in detail in the related repositories of this learning series (Python, NumPy, Pandas EDA, Feature Engineering). Refer to those repositories so you don’t have to re-learn the same topics.

## Overview

This repository is a practical notebook-based workspace for learning how to prepare customer data for analysis. The current notebook uses a small, illustrative customer dataset with inconsistent names, email addresses, phone-number formatting, missing values, addresses, and customer categories.

The focus is on turning untidy fields into more consistent, analysis-ready columns using Python and Pandas.

## Notebook

| Notebook | Focus |
|:--|:--|
| [01_Customer_Data_Cleaning_and_Analytic.ipynb](./01_Customer_Data_Cleaning_and_Analytic.ipynb) | Customer-data inspection, text cleaning, field extraction, and filtering |

## What You'll Practise

- Understanding rows, columns, features, and common data types
- Creating a Pandas DataFrame from structured records
- Removing leading/trailing whitespace and standardising names
- Normalising phone-number strings by removing separators
- Extracting six-digit PIN codes from address text with regular expressions
- Extracting email usernames and domains
- Filtering records by email domain
- Checking whether text values contain a target city, regardless of letter case
- Applying string operations to selected columns

## Example Data-Cleaning Workflow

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

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/shivamkumar98017/data-viz-lab.git
cd data-viz-lab
```

### 2. Open the notebook

Open `01_Customer_Data_Cleaning_and_Analytic.ipynb` in Google Colab or Jupyter Notebook. The notebook is designed for a Python 3 environment.

### 3. Install the core libraries (if needed)

```bash
pip install pandas numpy
```

### 4. Run and experiment

Run the cells in order, inspect the DataFrame after each transformation, and try variations of the sample values. Pay particular attention to how missing values behave during string extraction and filtering.

## Suggested Next Improvements

- Add before-and-after data-quality checks
- Add explicit missing-value and duplicate analysis
- Add summary tables and documented analytical questions
- Add visualisations with Matplotlib or Seaborn when the dataset supports them
- Add a larger, documented dataset and a reproducible analysis

These are potential extensions, not claims about features already implemented in the current notebook.

## Related Projects

- [Pandas EDA Practice](https://github.com/shivamkumar98017/Pandas-EDA-Practice) — broader Pandas practice and an EDA case study
- [NumPy Playground](https://github.com/shivamkumar98017/numpy-playground) — numerical computing fundamentals
- [Feature Engineering](https://github.com/shivamkumar98017/Feature-Engineering) — derived features and statistical preparation

## Author

**Shivam Kumar**  
AI/ML and Data Analytics learner

[GitHub](https://github.com/shivamkumar98017) · [LinkedIn](https://www.linkedin.com/in/shivam-kumar-b24677431/)

---

<p align="center"><sub>Built as a hands-on learning project. Feedback and suggestions are welcome.</sub></p>
