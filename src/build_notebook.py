import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

# Title & Metadata Cell
cells.append(nbf.v4.new_markdown_cell(
    "# Customer Churn Analysis - Exploratory Data Analysis & Cleaning\n"
    "**Project:** IBM Telco Customer Churn Analysis (Week 1)\n"
    "**Objective:** Perform data acquisition, inspection, data cleaning, descriptive statistics, and visualization."
))

# Step 1: Data Acquisition & Setup
cells.append(nbf.v4.new_markdown_cell("## 1. Environment Setup & Data Loading"))
cells.append(nbf.v4.new_code_cell(
    "# Import core analytical and visualization libraries\n"
    "import pandas as pd\n"
    "import numpy as np\n"
    "import matplotlib.pyplot as plt\n"
    "import seaborn as sns\n\n"
    "# Configure visualization aesthetics\n"
    "sns.set_theme(style=\"whitegrid\")\n"
    "plt.rcParams.update({'font.size': 11})\n\n"
    "# Load raw dataset\n"
    "df_raw = pd.read_csv('../data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv')\n"
    "print(f'Raw Dataset Dimensions: {df_raw.shape[0]} rows, {df_raw.shape[1]} columns')"
))

# Step 2: Data Inspection
cells.append(nbf.v4.new_markdown_cell("## 2. Data Inspection & Quality Audit"))
cells.append(nbf.v4.new_code_cell(
    "# 1. Head and Tail Inspection\n"
    "print('First 5 records:')\n"
    "display(df_raw.head())\n\n"
    "# 2. Dataset Info and Data Types\n"
    "print('\\nDataset Info:')\n"
    "df_raw.info()\n\n"
    "# 3. Check for Explicit Nulls and Blank Strings\n"
    "print('\\nExplicit Missing Values:')\n"
    "print(df_raw.isnull().sum())\n"
    "blank_tc = (df_raw['TotalCharges'].astype(str).str.strip() == '').sum()\n"
    "print(f'Blank whitespace strings in TotalCharges: {blank_tc}')\n"
    "print(f'Duplicate Rows: {df_raw.duplicated().sum()}')"
))

# Step 3: Data Cleaning & Preprocessing
cells.append(nbf.v4.new_markdown_cell("## 3. Data Cleaning & Zero Imputation"))
cells.append(nbf.v4.new_code_cell(
    "# Copy raw dataframe\n"
    "df = df_raw.copy()\n\n"
    "# Convert TotalCharges to float64, coercing invalid strings to NaN\n"
    "df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')\n\n"
    "# Investigate coerced NaNs\n"
    "missing_tc = df[df['TotalCharges'].isna()]\n"
    "print(f'Unmasked {len(missing_tc)} missing values in TotalCharges:')\n"
    "display(missing_tc[['customerID', 'tenure', 'MonthlyCharges', 'TotalCharges', 'Churn']])\n\n"
    "# Impute 0.0 for new customers with tenure = 0\n"
    "df['TotalCharges'] = df['TotalCharges'].fillna(0.0)\n\n"
    "# Enforce strict data types\n"
    "df['tenure'] = df['tenure'].astype('int64')\n"
    "df['MonthlyCharges'] = df['MonthlyCharges'].astype('float64')\n"
    "df['TotalCharges'] = df['TotalCharges'].astype('float64')\n\n"
    "# Save processed dataset\n"
    "df.to_csv('../data/processed/customer_churn_cleaned.csv', index=False)\n"
    "print('Cleaned dataset saved successfully to ../data/processed/customer_churn_cleaned.csv')"
))

# Step 4: Exploratory Data Analysis
cells.append(nbf.v4.new_markdown_cell("## 4. Exploratory Data Analysis & Descriptive Statistics"))
cells.append(nbf.v4.new_code_cell(
    "# Calculate descriptive statistics for numerical features\n"
    "num_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']\n"
    "stats_df = pd.DataFrame({\n"
    "    'Mean': df[num_cols].mean(),\n"
    "    'Median': df[num_cols].median(),\n"
    "    'Std Dev': df[num_cols].std(),\n"
    "    'Min': df[num_cols].min(),\n"
    "    '25% (Q1)': df[num_cols].quantile(0.25),\n"
    "    '50% (Q2)': df[num_cols].quantile(0.50),\n"
    "    '75% (Q3)': df[num_cols].quantile(0.75),\n"
    "    'Max': df[num_cols].max()\n"
    "})\n"
    "display(stats_df)\n\n"
    "# Churn target distribution\n"
    "print('\\nTarget Churn Distribution:')\n"
    "display(df['Churn'].value_counts(normalize=True) * 100)"
))

# Step 5: Data Visualization
cells.append(nbf.v4.new_markdown_cell("## 5. Visualizing Churn Drivers & Relationships"))
cells.append(nbf.v4.new_code_cell(
    "# Plot 1: Target Churn Distribution\n"
    "fig, ax = plt.subplots(1, 2, figsize=(12, 5))\n"
    "df['Churn'].value_counts().plot(kind='bar', ax=ax[0], color=['#2b5c8f', '#d9534f'], rot=0)\n"
    "ax[0].set_title('Customer Churn Count')\n"
    "df['Churn'].value_counts().plot(kind='pie', ax=ax[1], autopct='%1.1f%%', colors=['#2b5c8f', '#d9534f'], startangle=90)\n"
    "ax[1].set_title('Customer Churn Percentage')\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

cells.append(nbf.v4.new_code_cell(
    "# Plot 2: Categorical Churn Rates across Contract, Internet Service, and Payment Method\n"
    "fig, axes = plt.subplots(2, 3, figsize=(18, 10))\n"
    "key_cats = ['Contract', 'InternetService', 'PaymentMethod', 'SeniorCitizen', 'Partner', 'Dependents']\n\n"
    "for i, col in enumerate(key_cats):\n"
    "    r, c = divmod(i, 3)\n"
    "    rates = df.groupby(col, observed=False)['Churn'].apply(lambda x: (x == 'Yes').mean() * 100).reset_index()\n"
    "    sns.barplot(data=rates, x=col, y='Churn', ax=axes[r, c], palette='viridis', hue=col, legend=False)\n"
    "    axes[r, c].set_title(f'Churn Rate by {col}')\n"
    "    axes[r, c].set_ylabel('Churn Rate (%)')\n"
    "    axes[r, c].tick_params(axis='x', rotation=15)\n\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

nb['cells'] = cells

with open(r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\notebooks\customer_churn_eda.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

print("Jupyter notebook customer_churn_eda.ipynb successfully generated using nbformat!")
