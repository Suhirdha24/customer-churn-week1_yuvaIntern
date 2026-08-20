import pandas as pd
import numpy as np

# Load raw dataset
raw_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\data\raw\WA_Fn-UseC_-Telco-Customer-Churn.csv'
cleaned_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\data\processed\customer_churn_cleaned.csv'

df = pd.read_csv(raw_path)

print("=== STEP 3: DATA INSPECTION ===")
print("\n--- 1. SHAPE ---")
print("Shape:", df.shape)

print("\n--- 2. COLUMNS ---")
print("Columns:", df.columns.tolist())

print("\n--- 3. HEAD ---")
print(df.head(5).to_string())

print("\n--- 4. TAIL ---")
print(df.tail(5).to_string())

print("\n--- 5. INFO ---")
df.info()

print("\n--- 6. DESCRIBE (ALL) ---")
print(df.describe(include="all").T.to_string())

print("\n--- 7. EXPLICIT MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- 8. EMPTY / WHITESPACE STRINGS ---")
for col in df.columns:
    if df[col].dtype == 'object':
        space_count = df[col].apply(lambda x: str(x).strip() == '').sum()
        if space_count > 0:
            print(f"Column '{col}' has {space_count} blank/whitespace string values.")

print("\n--- 9. DUPLICATES ---")
dup_count = df.duplicated().sum()
print(f"Total duplicate rows: {dup_count}")

print("\n=== STEP 4: DATA CLEANING ===")

# Convert TotalCharges to numeric (coerce blank strings to NaN)
df['TotalCharges_num'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
nan_total_charges = df[df['TotalCharges_num'].isna()]
print(f"\nMissing values created in TotalCharges after numeric conversion: {len(nan_total_charges)}")
print("Records with missing TotalCharges:")
print(nan_total_charges[['customerID', 'tenure', 'MonthlyCharges', 'TotalCharges', 'Churn']].to_string())

# Rationale and Imputation:
# Since all 11 records have tenure = 0, these are brand new customers who have not completed their first month.
# Therefore, setting TotalCharges = 0.0 is exact and domain-correct, retaining 100% of data.
df['TotalCharges'] = df['TotalCharges_num'].fillna(0.0)
df.drop(columns=['TotalCharges_num'], inplace=True)

# Data type enforcement
df['tenure'] = df['tenure'].astype('int64')
df['MonthlyCharges'] = df['MonthlyCharges'].astype('float64')
df['TotalCharges'] = df['TotalCharges'].astype('float64')

# Check duplicates again
clean_dup_count = df.duplicated().sum()
if clean_dup_count > 0:
    df.drop_duplicates(inplace=True)
    print(f"Removed {clean_dup_count} duplicate rows.")

# Verify clean data state
print("\nCleaned Data Summary:")
print("Cleaned Shape:", df.shape)
print("Cleaned TotalCharges Nulls:", df['TotalCharges'].isnull().sum())
print("Cleaned Dtypes:")
print(df.dtypes)

# Save to processed folder
df.to_csv(cleaned_path, index=False)
print(f"\nCleaned dataset successfully saved to: {cleaned_path}")
