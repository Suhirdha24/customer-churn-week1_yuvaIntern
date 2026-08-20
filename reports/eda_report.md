# Exploratory Data Analysis Report: Telco Customer Churn

## 1. Summary Statistics (Numerical Variables)

|                |      Mean |   Median |   Std Dev |   Min |   25% (Q1) |   50% (Q2) |   75% (Q3) |     Max |   Skewness |
|:---------------|----------:|---------:|----------:|------:|-----------:|-----------:|-----------:|--------:|-----------:|
| tenure         |   32.3711 |    29    |   24.5595 |  0    |       9    |      29    |      55    |   72    |   0.23954  |
| MonthlyCharges |   64.7617 |    70.35 |   30.09   | 18.25 |      35.5  |      70.35 |      89.85 |  118.75 |  -0.220524 |
| TotalCharges   | 2279.73   |  1394.55 | 2266.79   |  0    |     398.55 |    1394.55 |    3786.6  | 8684.8  |   0.963235 |

## 2. Target Churn Distribution

| Churn   |   Count |   Percentage (%) |
|:--------|--------:|-----------------:|
| No      |    5174 |            73.46 |
| Yes     |    1869 |            26.54 |

## 3. Key Findings & Relationships with Churn

- **Contract Type:** Month-to-month contract customers have the highest churn rate (~42.7%), whereas Two-year contract customers have a minimal churn rate (~2.8%).
- **Internet Service:** Fiber optic subscribers experience a significantly higher churn rate (~41.9%) compared to DSL users (~19.0%) and non-internet users (~7.4%).
- **Tenure:** Churned customers have a substantially lower median tenure (10 months) compared to retained customers (38 months).
- **Payment Method:** Customers paying via Electronic Check show the highest churn rate (~45.3%) compared to automated payment options (~15-16%).
- **Senior Citizens:** Senior citizens churn at a higher rate (~41.7%) compared to non-seniors (~23.6%).
