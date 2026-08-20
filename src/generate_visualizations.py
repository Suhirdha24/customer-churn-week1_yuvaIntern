import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 11})

viz_dir = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\visualizations'
raw_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\data\raw\WA_Fn-UseC_-Telco-Customer-Churn.csv'
cleaned_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\data\processed\customer_churn_cleaned.csv'

os.makedirs(viz_dir, exist_ok=True)

df_raw = pd.read_csv(raw_path)
df_clean = pd.read_csv(cleaned_path)

print("Generating 5 Professional Visualizations...", flush=True)

# --- VISUALIZATION 1: Missing Values Analysis (Before vs After) ---
missing_before = df_raw.isnull().sum()
missing_before['TotalCharges'] = (df_raw['TotalCharges'].astype(str).str.strip() == '').sum()

missing_after = df_clean.isnull().sum()

missing_df = pd.DataFrame({
    'Before Cleaning': missing_before,
    'After Cleaning': missing_after
})
missing_summary = missing_df.loc[['TotalCharges', 'tenure', 'MonthlyCharges', 'Contract', 'PaymentMethod']]

fig, ax = plt.subplots(figsize=(10, 6))
missing_summary.plot(kind='bar', ax=ax, color=['#d9534f', '#2b5c8f'], width=0.6, rot=0)
ax.set_title('Missing Values Count Before and After Data Cleaning', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Number of Missing Values', fontsize=12)
ax.set_xlabel('Dataset Features', fontsize=12)
ax.set_ylim(0, 15)
for p in ax.patches:
    val = int(p.get_height())
    if val > 0:
        ax.annotate(f"{val}", (p.get_x() + p.get_width() / 2., val + 0.3),
                    ha='center', va='bottom', fontweight='bold', fontsize=11)
    else:
        ax.annotate("0", (p.get_x() + p.get_width() / 2., 0.3),
                    ha='center', va='bottom', fontweight='bold', fontsize=11, color='#2b5c8f')

plt.tight_layout()
viz1_path = os.path.join(viz_dir, 'missing_values_analysis.png')
plt.savefig(viz1_path, dpi=300)
plt.close()
print("Saved Viz 1:", viz1_path, flush=True)


# --- VISUALIZATION 2: Customer Churn Distribution ---
fig, ax = plt.subplots(figsize=(8, 6))
churn_counts = df_clean['Churn'].value_counts()
total_customers = len(df_clean)

colors = ['#2b5c8f', '#d9534f']
bars = ax.bar(churn_counts.index, churn_counts.values, color=colors, width=0.5, edgecolor='black', linewidth=1.2)

ax.set_title('Customer Churn Distribution', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Churn Status', fontsize=12, labelpad=10)
ax.set_ylabel('Number of Customers', fontsize=12, labelpad=10)
ax.set_ylim(0, 6000)

for bar in bars:
    height = bar.get_height()
    pct = (height / total_customers) * 100
    ax.annotate(f'{height:,}\n({pct:.1f}%)',
                xy=(bar.get_x() + bar.get_width() / 2, height / 2),
                xytext=(0, 0), textcoords="offset points",
                ha='center', va='center', color='white', fontweight='bold', fontsize=12)

plt.tight_layout()
viz2_path = os.path.join(viz_dir, 'churn_distribution_detail.png')
plt.savefig(viz2_path, dpi=300)
plt.close()
print("Saved Viz 2:", viz2_path, flush=True)


# --- VISUALIZATION 3: Monthly Charges Distribution ---
fig, ax = plt.subplots(figsize=(10, 6))
sns.histplot(data=df_clean, x='MonthlyCharges', kde=True, color='#1f77b4', bins=30, ax=ax, edgecolor='black', alpha=0.7)
mean_mc = df_clean['MonthlyCharges'].mean()
median_mc = df_clean['MonthlyCharges'].median()

ax.axvline(mean_mc, color='red', linestyle='--', linewidth=2, label=f'Mean (${mean_mc:.2f})')
ax.axvline(median_mc, color='green', linestyle='-', linewidth=2, label=f'Median (${median_mc:.2f})')

ax.set_title('Distribution of Customer Monthly Charges ($)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Monthly Charges ($)', fontsize=12, labelpad=10)
ax.set_ylabel('Customer Count', fontsize=12, labelpad=10)
ax.legend(fontsize=11)
ax.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
viz3_path = os.path.join(viz_dir, 'monthly_charges_distribution.png')
plt.savefig(viz3_path, dpi=300)
plt.close()
print("Saved Viz 3:", viz3_path, flush=True)


# --- VISUALIZATION 4: Tenure vs Churn (Boxplot) ---
fig, ax = plt.subplots(figsize=(9, 6))
sns.boxplot(data=df_clean, x='Churn', y='tenure', ax=ax, palette={'No': '#2b5c8f', 'Yes': '#d9534f'}, hue='Churn', legend=False, width=0.4, boxprops=dict(alpha=0.85))
sns.stripplot(data=df_clean, x='Churn', y='tenure', ax=ax, color='black', alpha=0.15, jitter=0.25, size=4)

ax.set_title('Customer Tenure Comparison by Churn Status', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Churn Status', fontsize=12, labelpad=10)
ax.set_ylabel('Tenure (Months)', fontsize=12, labelpad=10)

medians = df_clean.groupby('Churn')['tenure'].median()
for i, status in enumerate(['No', 'Yes']):
    ax.text(i, medians[status] + 2, f'Median: {int(medians[status])} mos',
            horizontalalignment='center', fontweight='bold', color='white',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='black', alpha=0.7))

plt.tight_layout()
viz4_path = os.path.join(viz_dir, 'tenure_vs_churn_boxplot.png')
plt.savefig(viz4_path, dpi=300)
plt.close()
print("Saved Viz 4:", viz4_path, flush=True)


# --- VISUALIZATION 5: Correlation Heatmap ---
df_corr = df_clean[['SeniorCitizen', 'tenure', 'MonthlyCharges', 'TotalCharges']].copy()
df_corr['Churn_Binary'] = (df_clean['Churn'] == 'Yes').astype(int)

corr_matrix = df_corr.corr()

fig, ax = plt.subplots(figsize=(8.5, 7))
sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='Blues', vmin=-1, vmax=1,
            square=True, linewidths=1, ax=ax, cbar_kws={"shrink": .8})

ax.set_title('Correlation Heatmap of Numerical Features & Churn', fontsize=14, fontweight='bold', pad=15)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

plt.tight_layout()
viz5_path = os.path.join(viz_dir, 'correlation_heatmap.png')
plt.savefig(viz5_path, dpi=300)
plt.close()
print("Saved Viz 5:", viz5_path, flush=True)

print("All 5 visualizations generated successfully!", flush=True)
