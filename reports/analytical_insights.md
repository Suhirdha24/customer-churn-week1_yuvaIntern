# Analytical Insights: IBM Telco Customer Churn

## Executive Summary

This report presents the complete data acquisition, cleaning, preprocessing, and exploratory data analysis process carried out on the IBM Telco Customer Churn dataset. The objective of the work was to simulate the initial data preparation stage of a real-world data science project, where raw data must be inspected, cleaned, transformed, and explored before it can be used for statistical analysis or machine learning.

The dataset contains customer demographic information, service subscriptions, account details, tenure, monthly charges, total charges, and customer churn status. The analysis began with acquiring and loading the dataset using Python and the Pandas library. A detailed inspection was then performed to understand the structure of the data, identify missing or blank values, check duplicate records, examine data types, and generate descriptive statistics.

Special attention was given to data quality issues, including the conversion of incorrectly formatted numerical fields and the handling of missing values. Each cleaning decision was documented with an explanation of its rationale to ensure that the preprocessing process remained transparent and reproducible.

Exploratory data analysis was performed using statistical summaries and multiple visualizations created with Matplotlib and Seaborn. The analysis explored customer churn distribution, monthly charge patterns, customer tenure, and relationships among important numerical variables. These visualizations helped identify meaningful patterns that can be investigated further in later stages of the project.

The final report includes the methodology, important Python code segments, visual outputs, analytical observations, challenges encountered, and key insights. The cleaned dataset and source code were also organized into a structured GitHub repository to ensure reproducibility and future development of the project.

---

## Key Analytical Insights

### 1. Overall Churn Baseline (~26.5%)
* **Finding:** Out of 7,043 total customers, **1,869 customers churned**, resulting in an overall baseline churn rate of **26.54%** (with 5,174 or **73.46%** retained).
* **Business Significance:** More than 1 in 4 customers leave the service, indicating a significant revenue leak requiring targeted retention strategies.

### 2. Tenure Dynamics: High Early-Stage Vulnerability
* **Finding:** Customers with shorter tenures churn far more frequently.
  * **Churned Customers Median Tenure:** **10.0 months** (Mean: 17.98 months)
  * **Retained Customers Median Tenure:** **38.0 months** (Mean: 37.57 months)
* **Pattern:** The highest customer attrition occurs within the first 0–12 months of service. Once a customer passes 24 months, retention increases substantially.

### 3. Contract Type as the Primary Churn Predictor
* **Finding:** Long-term contractual commitments drastically suppress customer churn.
  * **Month-to-Month Contracts:** **42.71% churn rate** (1,655 / 3,875 customers)
  * **One-Year Contracts:** **11.27% churn rate** (166 / 1,473 customers)
  * **Two-Year Contracts:** **2.83% churn rate** (48 / 1,695 customers)
* **Insight:** Month-to-month customers account for **88.5% of all churned customers** (1,655 out of 1,869). Transitioning customers to annual contracts is the single most impactful lever for churn reduction.

### 4. Impact of Monthly Charges & Price Sensitivity
* **Finding:** Higher monthly charges are directly associated with increased customer churn.
  * **Churned Customers Mean Monthly Charge:** **$74.44** (Median: $79.65)
  * **Retained Customers Mean Monthly Charge:** **$61.27** (Median: $64.42)
* **Insight:** Customers paying in the upper price bracket ($70–$110/month) churn at higher rates, particularly when combined with Fiber Optic service where churn reaches **41.89%** (vs **18.96%** for DSL).

### 5. Multi-Variable Numerical Correlations & Financial Accumulation
* **Finding:** Strong linear correlation exists between accumulated tenure and total revenue, while tenure inversely impacts churn:
  * **`tenure` vs `TotalCharges`:** Strong positive correlation (**r = +0.826**)
  * **`MonthlyCharges` vs `TotalCharges`:** Positive correlation (**r = +0.651**)
  * **`tenure` vs `Churn`:** Negative correlation (**r = -0.352**)
  * **`MonthlyCharges` vs `Churn`:** Positive correlation (**r = +0.193**)

---

## Secondary Observations & Operational Risk Factors

* **Payment Method Friction:** Customers paying via **Electronic Check** experience a **45.29% churn rate**, compared to only **15.24%–16.71%** for automated bank transfers or credit card payments.
* **Tech Support & Online Security Protection:** Customers without **Tech Support** (41.64% churn) or **Online Security** (41.77% churn) are nearly 3x more likely to churn than customers subscribed to these security add-ons (~14.6%–15.2% churn).
* **Senior Citizen Risk Profile:** Senior citizens exhibit a significantly elevated churn rate of **41.68%** compared to non-senior customers (**23.61%**).
