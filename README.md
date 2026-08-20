# Customer Churn Analysis - Week 1 Deliverable

![Project Status](https://img.shields.io/badge/Project%20Status-Week%201%20Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-3.0.5-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

An end-to-end Data Science project focused on analyzing customer attrition in the telecommunications industry using the IBM Telco Customer Churn dataset. This repository contains the complete Week 1 deliverables spanning automated data acquisition, systematic data cleaning, domain-justified imputation, descriptive exploratory data analysis (EDA), professional chart generation, and executive reporting.

---

## Executive Summary

This report presents the complete data acquisition, cleaning, preprocessing, and exploratory data analysis process carried out on the IBM Telco Customer Churn dataset. The objective of the work was to simulate the initial data preparation stage of a real-world data science project, where raw data must be inspected, cleaned, transformed, and explored before it can be used for statistical analysis or machine learning.

The dataset contains customer demographic information, service subscriptions, account details, tenure, monthly charges, total charges, and customer churn status. The analysis began with acquiring and loading the dataset using Python and the Pandas library. A detailed inspection was then performed to understand the structure of the data, identify missing or blank values, check duplicate records, examine data types, and generate descriptive statistics.

Special attention was given to data quality issues, including the conversion of incorrectly formatted numerical fields and the handling of missing values. Each cleaning decision was documented with an explanation of its rationale to ensure that the preprocessing process remained transparent and reproducible.

Exploratory data analysis was performed using statistical summaries and multiple visualizations created with Matplotlib and Seaborn. The analysis explored customer churn distribution, monthly charge patterns, customer tenure, and relationships among important numerical variables. These visualizations helped identify meaningful patterns that can be investigated further in later stages of the project.

The final report includes the methodology, important Python code segments, visual outputs, analytical observations, challenges encountered, and key insights. The cleaned dataset and source code were also organized into a structured GitHub repository to ensure reproducibility and future development of the project.

---

## Table of Contents
- [Executive Summary](#executive-summary)
- [Project Overview](#project-overview)
- [Dataset Information](#dataset-information)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Installation Instructions](#installation-instructions)
- [How to Run the Project](#how-to-run-the-project)
- [Data Cleaning Process](#data-cleaning-process)
- [Exploratory Analysis Summary](#exploratory-analysis-summary)
- [Visualizations](#visualizations)
- [Key Insights](#key-insights)
- [Future Improvements](#future-improvements)

---

## Project Overview

In the telecommunications sector, acquiring new customers costs 5x to 7x more than retaining existing ones. Predicting customer churn—identifying subscribers likely to cancel their service contracts—enables telecom providers to deploy targeted retention offers, improve customer satisfaction, and protect recurring monthly revenue.

The **Customer Churn Analysis - Week 1** milestone establishes a foundational data engineering and exploratory analytics pipeline. It transforms raw, unverified customer data into a high-integrity processed dataset ready for predictive machine learning models in subsequent project phases.

---

## Dataset Information

- **Dataset Name:** IBM Telco Customer Churn Dataset
- **Source:** IBM Sample Datasets / Kaggle (`WA_Fn-UseC_-Telco-Customer-Churn.csv`)
- **Dimensions:** 7,043 Customer Records × 21 Features
- **Target Variable:** `Churn` (Categorical: `Yes` [1,869 / 26.54%], `No` [5,174 / 73.46%])

### Feature Domain Classification
| Domain Category | Features | Description & Values |
| :--- | :--- | :--- |
| **Demographics** | `gender`, `SeniorCitizen`, `Partner`, `Dependents` | Gender, senior status (0/1), partner & dependent presence |
| **Subscribed Services** | `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies` | Voice, internet connection type (DSL, Fiber optic, None), and security/entertainment add-ons |
| **Account Details** | `tenure`, `Contract`, `PaperlessBilling`, `PaymentMethod` | Tenure in months (0–72), contract type (Month-to-month, 1-yr, 2-yr), billing method |
| **Financial Charges** | `MonthlyCharges`, `TotalCharges` | Monthly bill ($18.25–$118.75) and cumulative billed amount ($0.00–$8,684.80) |
| **Identifier** | `customerID` | Unique customer ID string |

---

## Project Structure

```
customer-churn-week1/
│
├── data/
│   ├── raw/
│   │   └── WA_Fn-UseC_-Telco-Customer-Churn.csv   # Raw unmodified dataset
│   └── processed/
│       └── customer_churn_cleaned.csv            # Cleaned & processed dataset
│
├── notebooks/
│   └── customer_churn_eda.ipynb                  # Interactive EDA Jupyter notebook
│
├── src/
│   ├── data_analysis.py                          # Utility analysis & missing value functions
│   ├── inspect_and_clean.py                      # Data inspection & zero-imputation pipeline
│   ├── eda_analysis.py                           # Descriptive statistical analysis script
│   ├── generate_visualizations.py               # 300-DPI high-res plot generator
│   ├── create_word_report.py                     # Automated python-docx report builder
│   └── build_notebook.py                         # Valid nbformat notebook builder
│
├── visualizations/                               # Generated high-resolution charts
│   ├── missing_values_analysis.png
│   ├── churn_distribution_detail.png
│   ├── monthly_charges_distribution.png
│   ├── tenure_vs_churn_boxplot.png
│   └── correlation_heatmap.png
│
├── reports/                                      # Project documentation & reports
│   ├── data_acquisition_report.md
│   ├── eda_report.md
│   ├── analytical_insights.md
│   └── Week_1_Data_Acquisition_Cleaning_EDA_Report.docx
│
├── .gitignore                                    # Git ignore rules
├── README.md                                     # Project README
└── requirements.txt                              # Project dependencies
```

---

## Technologies Used

- **Python 3.13:** Core programming language environment.
- **Pandas 3.0.5 & NumPy 2.5.2:** Data structure manipulation, numerical operations, and vectorized computations.
- **Matplotlib 3.11.1 & Seaborn 0.13.2:** Data visualization and plot rendering (configured with non-interactive `Agg` backend).
- **Scikit-Learn 1.9.0:** Data preprocessing and analytics metric utilities.
- **Python-Docx 1.2.0:** Programmatic Word document (`.docx`) report generation.
- **Jupyter Notebook:** Interactive environment for EDA experimentation.

---

## Installation Instructions

### Prerequisites
- Python 3.10+ installed on your system.
- Git version control installed.

### Setup Steps
1. **Clone or Navigate to the Repository:**
   ```bash
   cd customer-churn-week1
   ```

2. **Create a Python Virtual Environment:**
   - **Windows:**
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install Required Packages:**
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run the Project

Execute the Python scripts in sequence to inspect, clean, analyze, visualize, and generate reports:

1. **Step 1: Download & Inspect Raw Data:**
   ```bash
   python src/inspect_and_clean.py
   ```
   *Output:* Inspects raw dataset schema, unmasks missing values in `TotalCharges`, imputes `$0.00` for new customers (`tenure == 0`), and exports `data/processed/customer_churn_cleaned.csv`.

2. **Step 2: Run Exploratory Data Analysis:**
   ```bash
   python src/eda_analysis.py
   ```
   *Output:* Computes descriptive statistics, calculates churn rates across categorical features, and generates `reports/eda_report.md`.

3. **Step 3: Generate High-Resolution Visualizations:**
   ```bash
   python src/generate_visualizations.py
   ```
   *Output:* Saves 5 high-resolution PNG charts in the `visualizations/` folder.

4. **Step 4: Generate Executive Word Document Report:**
   ```bash
   python src/create_word_report.py
   ```
   *Output:* Generates the complete Word report at `reports/Week_1_Data_Acquisition_Cleaning_EDA_Report.docx`.

5. **Step 5: Run Jupyter Notebook:**
   ```bash
   jupyter notebook notebooks/customer_churn_eda.ipynb
   ```

---

## Data Cleaning Process

1. **Unmasking Missing Values:**
   - The raw CSV contained 11 blank whitespace strings (`' '`) in `TotalCharges` rather than standard `NaN` values.
   - Executed `pd.to_numeric(df['TotalCharges'], errors='coerce')` to unmask these 11 hidden missing entries.

2. **Domain-Justified Imputation:**
   - Cross-referencing isolated records showed that all 11 accounts had a `tenure` of exactly `0` months.
   - *Rationale:* These records represent newly enrolled customers who have not completed their first billing cycle. Assigning `TotalCharges = 0.0` perfectly reflects business logic ($0 cumulative billing for 0 months tenure) and preserves 100% of rows without data deletion.

3. **Data Type Enforcement:**
   - Cast `tenure` to `int64`.
   - Cast `MonthlyCharges` and `TotalCharges` to `float64`.
   - Verified 0 duplicate rows (`df.duplicated().sum() == 0`).

---

## Exploratory Analysis Summary

### Summary Statistics (Numerical Variables)
| Metric | `tenure` (months) | `MonthlyCharges` ($) | `TotalCharges` ($) |
| :--- | :--- | :--- | :--- |
| **Mean** | 32.37 | $64.76 | $2,279.73 |
| **Median (50%)** | 29.00 | $70.35 | $1,394.55 |
| **Std Dev** | 24.56 | $30.09 | $2,266.79 |
| **Min** | 0.00 | $18.25 | $0.00 |
| **25% (Q1)** | 9.00 | $35.50 | $398.55 |
| **75% (Q3)** | 55.00 | $89.85 | $3,786.60 |
| **Max** | 72.00 | $118.75 | $8,684.80 |
| **Skewness** | +0.24 (Slight Right) | -0.22 (Slight Left) | +0.96 (Right Skewed) |

---

## Visualizations

The following 5 professional visualizations are generated and stored in `visualizations/`:

1. **`missing_values_analysis.png`:** Bar chart comparing missing value counts before and after data cleaning.
2. **`churn_distribution_detail.png`:** Target distribution plot highlighting count and percentage split (73.5% Retained vs 26.5% Churned).
3. **`monthly_charges_distribution.png`:** Bimodal histogram and KDE of monthly charges with mean ($64.76) and median ($70.35) reference lines.
4. **`tenure_vs_churn_boxplot.png`:** Box plot demonstrating early tenure customer vulnerability (median tenure 10 mos for churned vs 38 mos for retained).
5. **`correlation_heatmap.png`:** Annotated correlation matrix across numerical features and binary churn status.

---

## Key Insights

1. **Baseline Churn Rate (26.54%):** Over a quarter of all customers churn, posing a high priority revenue risk.
2. **Early Tenure Vulnerability:** Churned customers have a median tenure of **10 months** vs. **38 months** for retained customers. The highest drop-off occurs within the first 12 months.
3. **Contract Length Impact:** Month-to-month subscribers churn at **42.71%** (representing 88.5% of total churn), whereas 2-year contract holders churn at only **2.83%**.
4. **Price Sensitivity & Fiber Optic Disconnect:** High monthly charges ($70–$110/mo) drive churn. Fiber Optic subscribers churn at **41.89%** vs **18.96%** for DSL users.
5. **Payment Method Friction:** Electronic Check users experience a **45.29% churn rate**, compared to ~15-16% for automated credit card or bank transfer payments.
6. **Security Add-on Protection:** Customers with Tech Support (15.17% churn) or Online Security (14.61% churn) are 3x less likely to leave than customers without these services (~41.7% churn).

---

## Future Improvements

For Week 2 and subsequent project milestones, the pipeline will expand to include:
- **Feature Engineering:** Creating ratio features (e.g. `TotalCharges / tenure`), service count aggregates, and log-transforming skewed variables (`TotalCharges`).
- **Categorical Encoding:** One-Hot Encoding nominal fields (`Contract`, `PaymentMethod`, `InternetService`) and binary encoding demographic variables.
- **Feature Scaling:** Applying `StandardScaler` / `RobustScaler` to numerical inputs.
- **Predictive Model Training:** Building baseline and ensemble classifiers (Logistic Regression, Random Forest, Gradient Boosting, XGBoost).
- **Class Imbalance Remediation:** Incorporating SMOTE (Synthetic Minority Over-sampling Technique) and optimizing ROC-AUC and Precision-Recall metrics.
