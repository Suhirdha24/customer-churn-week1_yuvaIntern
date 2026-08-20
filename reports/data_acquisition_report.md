# Data Acquisition Report: IBM Telco Customer Churn

## 1. Dataset Overview
- **Dataset Name:** IBM Telco Customer Churn Dataset
- **Source:** IBM Sample Datasets / Kaggle (`WA_Fn-UseC_-Telco-Customer-Churn.csv`)
- **Downloaded Location:** [`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`](file:///c:/Users/Suhirdha%20K%20S/OneDrive/Pictures/DATA_SCIENCE_yuvaIntern/customer-churn-week1/data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv)
- **Source URL:** `https://raw.githubusercontent.com/treselle-systems/customer_churn_analysis/master/WA_Fn-UseC_-Telco-Customer-Churn.csv`

## 2. Dataset Dimensions
- **Number of Rows:** 7,043 customers
- **Number of Columns:** 21 attributes

## 3. Variable Breakdown & Important Features

### Target Variable
- **`Churn`**: Whether the customer churned within the last month (`Yes` or `No`).
  - `No`: 5,174 (73.5%)
  - `Yes`: 1,869 (26.5%)

### Demographic Attributes
- `gender`: Customer gender (`Male`, `Female`)
- `SeniorCitizen`: Whether the customer is a senior citizen (`1`, `0`)
- `Partner`: Whether the customer has a partner (`Yes`, `No`)
- `Dependents`: Whether the customer has dependents (`Yes`, `No`)

### Subscribed Services
- `PhoneService`: Whether the customer has a phone service (`Yes`, `No`)
- `MultipleLines`: Whether customer has multiple lines (`Yes`, `No`, `No phone service`)
- `InternetService`: Customer's internet service provider (`DSL`, `Fiber optic`, `No`)
- `OnlineSecurity`: Whether customer has online security service (`Yes`, `No`, `No internet service`)
- `OnlineBackup`: Whether customer has online backup (`Yes`, `No`, `No internet service`)
- `DeviceProtection`: Whether customer has device protection (`Yes`, `No`, `No internet service`)
- `TechSupport`: Whether customer has tech support (`Yes`, `No`, `No internet service`)
- `StreamingTV`: Whether customer has streaming TV (`Yes`, `No`, `No internet service`)
- `StreamingMovies`: Whether customer has streaming movies (`Yes`, `No`, `No internet service`)

### Account & Billing Information
- `tenure`: Number of months the customer has stayed with the company (0 to 72 months)
- `Contract`: The contract term (`Month-to-month`, `One year`, `Two year`)
- `PaperlessBilling`: Whether customer uses paperless billing (`Yes`, `No`)
- `PaymentMethod`: Payment method (`Electronic check`, `Mailed check`, `Bank transfer (automatic)`, `Credit card (automatic)`)
- `MonthlyCharges`: Amount charged to customer monthly
- `TotalCharges`: Total amount charged to customer over tenure

### Unique Identifier
- `customerID`: Customer unique ID string

## 4. Why This Dataset Was Selected
1. **Real-world Business Relevance:** Customer churn is a critical problem for subscription-based telecommunications providers.
2. **Comprehensive Feature Set:** Covers demographics, product/service usage, contracts, and financial metrics.
3. **Diverse Data Types:** Features both numerical (e.g. `tenure`, `MonthlyCharges`) and categorical variables (binary and multi-category).
4. **Realistic Challenges:** Features realistic data cleaning scenarios (e.g. whitespace values in `TotalCharges`) and mild class imbalance (26.5% positive churn cases).
