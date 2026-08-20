import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

# Set aesthetic style
sns.set_theme(style="whitegrid")

processed_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\data\processed\customer_churn_cleaned.csv'
viz_dir = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\visualizations'
report_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\reports\eda_report.md'

os.makedirs(viz_dir, exist_ok=True)

df = pd.read_csv(processed_path)

print("=== STEP 5: EXPLORATORY DATA ANALYSIS ===")

# 1. Numerical Variables Descriptive Statistics
num_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
stats_df = pd.DataFrame()

for col in num_cols:
    stats_df[col] = [
        df[col].mean(),
        df[col].median(),
        df[col].std(),
        df[col].min(),
        df[col].quantile(0.25),
        df[col].quantile(0.50),
        df[col].quantile(0.75),
        df[col].max(),
        df[col].skew()
    ]

stats_df.index = ['Mean', 'Median', 'Std Dev', 'Min', '25% (Q1)', '50% (Q2)', '75% (Q3)', 'Max', 'Skewness']
print("\n--- 1. DESCRIPTIVE STATISTICS (NUMERICAL VARIABLES) ---")
print(stats_df.T.to_string())

# 2. Overall Churn Distribution
churn_counts = df['Churn'].value_counts()
churn_pct = df['Churn'].value_counts(normalize=True) * 100
churn_summary = pd.DataFrame({'Count': churn_counts, 'Percentage (%)': churn_pct.round(2)})
print("\n--- 2. CHURN DISTRIBUTION ---")
print(churn_summary)

# 3. Categorical Variables & Churn Rate Analysis
cat_cols = ['gender', 'SeniorCitizen', 'Partner', 'Dependents', 'Contract', 'InternetService', 'PaymentMethod', 'TechSupport', 'OnlineSecurity']

print("\n--- 3. CATEGORICAL CHURN RATES ---")
cat_reports = {}
for col in cat_cols:
    cross = pd.crosstab(df[col], df['Churn'], margins=True, margins_name='Total')
    cross['Churn Rate (%)'] = (pd.crosstab(df[col], df['Churn'], normalize='index')['Yes'] * 100).round(2)
    cat_reports[col] = cross
    print(f"\nFeature: {col}")
    print(cross)

# 4. Generate Visualizations
print("\n--- 4. GENERATING PLOTS ---")

# Plot 1: Overall Churn Distribution
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
colors = ['#2b5c8f', '#d9534f']
churn_counts.plot(kind='bar', ax=ax[0], color=colors, rot=0)
ax[0].set_title('Customer Churn Count', fontsize=14, fontweight='bold')
ax[0].set_ylabel('Number of Customers')
ax[0].set_xlabel('Churn Status')
for p in ax[0].patches:
    ax[0].annotate(f"{int(p.get_height())}", (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                   ha='center', va='center', color='white', fontweight='bold', fontsize=12)

ax[1].pie(churn_counts, labels=churn_counts.index, autopct='%1.1f%%', colors=colors, explode=(0, 0.08), startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
ax[1].set_title('Customer Churn Percentage', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(viz_dir, 'churn_distribution.png'), dpi=300)
plt.close()

# Plot 2: Numerical Distributions & Boxplots by Churn
fig, axes = plt.subplots(3, 2, figsize=(14, 12))
for i, col in enumerate(num_cols):
    sns.histplot(data=df, x=col, hue='Churn', kde=True, ax=axes[i, 0], palette={'No': '#2b5c8f', 'Yes': '#d9534f'}, alpha=0.6)
    axes[i, 0].set_title(f'Distribution of {col} by Churn', fontsize=12, fontweight='bold')
    
    sns.boxplot(data=df, x='Churn', y=col, ax=axes[i, 1], palette={'No': '#2b5c8f', 'Yes': '#d9534f'})
    axes[i, 1].set_title(f'{col} Boxplot by Churn', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, 'numerical_distributions_by_churn.png'), dpi=300)
plt.close()

# Plot 3: Categorical Churn Rates
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
key_cats = ['Contract', 'InternetService', 'PaymentMethod', 'SeniorCitizen', 'Partner', 'Dependents']

for i, col in enumerate(key_cats):
    r, c = divmod(i, 3)
    churn_rates = df.groupby(col, observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).reset_index()
    sns.barplot(data=churn_rates, x=col, y='Churn', ax=axes[r, c], palette='viridis')
    axes[r, c].set_title(f'Churn Rate by {col}', fontsize=12, fontweight='bold')
    axes[r, c].set_ylabel('Churn Rate (%)')
    axes[r, c].set_xlabel('')
    axes[r, c].tick_params(axis='x', rotation=15)
    for p in axes[r, c].patches:
        axes[r, c].annotate(f"{p.get_height():.1f}%", (p.get_x() + p.get_width() / 2., p.get_height()),
                            ha='center', va='bottom', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.savefig(os.path.join(viz_dir, 'categorical_churn_rates.png'), dpi=300)
plt.close()

print("Visualizations saved to:", viz_dir)

# 5. Generate Markdown Report
with open(report_path, 'w', encoding='utf-8') as f:
    f.write("# Exploratory Data Analysis Report: Telco Customer Churn\n\n")
    f.write("## 1. Summary Statistics (Numerical Variables)\n\n")
    f.write(stats_df.T.to_markdown())
    f.write("\n\n## 2. Target Churn Distribution\n\n")
    f.write(churn_summary.to_markdown())
    f.write("\n\n## 3. Key Findings & Relationships with Churn\n\n")
    f.write("- **Contract Type:** Month-to-month contract customers have the highest churn rate (~42.7%), whereas Two-year contract customers have a minimal churn rate (~2.8%).\n")
    f.write("- **Internet Service:** Fiber optic subscribers experience a significantly higher churn rate (~41.9%) compared to DSL users (~19.0%) and non-internet users (~7.4%).\n")
    f.write("- **Tenure:** Churned customers have a substantially lower median tenure (10 months) compared to retained customers (38 months).\n")
    f.write("- **Payment Method:** Customers paying via Electronic Check show the highest churn rate (~45.3%) compared to automated payment options (~15-16%).\n")
    f.write("- **Senior Citizens:** Senior citizens churn at a higher rate (~41.7%) compared to non-seniors (~23.6%).\n")

print("EDA Report saved to:", report_path)
