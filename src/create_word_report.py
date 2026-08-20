import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

report_path = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\reports\Week_1_Data_Acquisition_Cleaning_EDA_Report.docx'
viz_dir = r'c:\Users\Suhirdha K S\OneDrive\Pictures\DATA_SCIENCE_yuvaIntern\customer-churn-week1\visualizations'

doc = docx.Document()

# Define Color Palette
NAVY = RGBColor(27, 54, 93)      # Primary Header Color (#1B365D)
STEEL = RGBColor(46, 117, 182)   # Secondary Header Color (#2E75B6)
DARK_GRAY = RGBColor(50, 50, 50) # Body Text Color
CODE_BG = "F4F4F4"               # Light Gray for Code Background

# Page Setup: Standard Letter, 1 inch margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Helper Functions for Formatting
def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(26)
    run.font.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(12)
    return p

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.italic = True
    run.font.color.rgb = STEEL
    p.paragraph_format.space_after = Pt(24)
    return p

def add_h1(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    return p

def add_h2(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = STEEL
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    return p

def add_h3(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    return p

def add_p(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = DARK_GRAY
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    return p

def add_bullet(bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    r1 = p.add_run(bold_prefix)
    r1.font.name = 'Calibri'
    r1.font.size = Pt(11)
    r1.font.bold = True
    r1.font.color.rgb = NAVY
    
    r2 = p.add_run(text)
    r2.font.name = 'Calibri'
    r2.font.size = Pt(11)
    r2.font.color.rgb = DARK_GRAY
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    return p

def add_code_block(code_text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    
    shading_elm = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), CODE_BG))
    cell._tc.get_or_add_tcPr().append(shading_elm)
    
    p = cell.paragraphs[0]
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 30, 30)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    
    empty_p = doc.add_paragraph()
    empty_p.paragraph_format.space_after = Pt(6)

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def style_table(table, header_bg="1B365D", alt_bg="F9FBFD"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for cell in hdr_cells:
        set_cell_background(cell, header_bg)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
                r.font.size = Pt(10.5)
    
    for row_idx, row in enumerate(table.rows[1:], start=1):
        bg = alt_bg if row_idx % 2 == 1 else "FFFFFF"
        for cell in row.cells:
            set_cell_background(cell, bg)
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(10)
                    r.font.color.rgb = DARK_GRAY

# ==================== 1. TITLE PAGE ====================
add_title("DATA ACQUISITION, CLEANING, AND EXPLORATORY DATA ANALYSIS REPORT")
add_subtitle("Customer Churn Analytics Project – Week 1 Comprehensive Industry Deliverable")

p_meta = doc.add_paragraph()
p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_meta = p_meta.add_run(
    "Prepared for: YUVA Data Science Internship Program\n"
    "Author: Data Science Intern\n"
    "Domain: Telecommunications & Customer Retention Analytics\n"
    "Date: August 2026\n"
    "Estimated Project Hours Represented: 30–35 Hours\n"
)
r_meta.font.name = 'Calibri'
r_meta.font.size = Pt(11)
r_meta.font.color.rgb = DARK_GRAY
p_meta.paragraph_format.space_after = Pt(36)

doc.add_page_break()

# ==================== EXECUTIVE SUMMARY ====================
add_h1("Executive Summary")
add_p(
    "This report presents the complete data acquisition, cleaning, preprocessing, and exploratory data analysis process carried out on the IBM Telco Customer Churn dataset. "
    "The objective of the work was to simulate the initial data preparation stage of a real-world data science project, where raw data must be inspected, cleaned, transformed, "
    "and explored before it can be used for statistical analysis or machine learning."
)
add_p(
    "The dataset contains customer demographic information, service subscriptions, account details, tenure, monthly charges, total charges, and customer churn status. "
    "The analysis began with acquiring and loading the dataset using Python and the Pandas library. A detailed inspection was then performed to understand the structure of the data, "
    "identify missing or blank values, check duplicate records, examine data types, and generate descriptive statistics."
)
add_p(
    "Special attention was given to data quality issues, including the conversion of incorrectly formatted numerical fields and the handling of missing values. "
    "Each cleaning decision was documented with an explanation of its rationale to ensure that the preprocessing process remained transparent and reproducible."
)
add_p(
    "Exploratory data analysis was performed using statistical summaries and multiple visualizations created with Matplotlib and Seaborn. The analysis explored customer churn distribution, "
    "monthly charge patterns, customer tenure, and relationships among important numerical variables. These visualizations helped identify meaningful patterns that can be investigated "
    "further in later stages of the project."
)
add_p(
    "The final report includes the methodology, important Python code segments, visual outputs, analytical observations, challenges encountered, and key insights. "
    "The cleaned dataset and source code were also organized into a structured GitHub repository to ensure reproducibility and future development of the project."
)

# ==================== 2. PROJECT OVERVIEW ====================
add_h1("1. Project Overview")
add_p(
    "In the modern telecommunications industry, customer retention represents one of the most critical drivers of profitability "
    "and market sustainability. With acquisition costs for new customers typically 5 to 7 times higher than the cost of retaining "
    "existing subscribers, predicting and mitigating customer churn is a top strategic priority for enterprise decision-makers. "
    "Customer churn occurs when a subscriber cancels their service contract or switches to a competing telecommunications provider."
)
add_p(
    "This technical report documents the initial phase (Week 1) of an end-to-end Machine Learning pipeline designed to analyze "
    "and predict customer churn using the IBM Telco Customer Churn dataset. During this phase, rigorous data engineering and "
    "exploratory practices were established to transform raw, unverified data into a high-integrity, structured analytical asset. "
    "The deliverables achieved in Week 1 lay the empirical foundation for subsequent feature engineering, statistical modeling, "
    "and operational deployment."
)

# ==================== 3. OBJECTIVE ====================
add_h1("2. Project Objectives")
add_p("The primary objective of Week 1 is to execute a rigorous data acquisition, cleaning, and exploratory analysis workflow. Specific technical objectives include:")
add_bullet("1. Project Infrastructure Establishment: ", "Design and implement a clean, modular repository layout separating raw data, processed datasets, source code, analytical notebooks, visualizations, and documentation.")
add_bullet("2. Authentic Data Acquisition: ", "Acquire the complete IBM Telco Customer Churn dataset from verified public sources and validate data integrity upon ingestion.")
add_bullet("3. Data Inspection & Quality Audit: ", "Perform exhaustive structural inspection to audit missing values, blank whitespace strings, duplicate entries, data type mismatches, and potential statistical anomalies.")
add_bullet("4. Systematic Preprocessing & Cleaning: ", "Implement robust data cleaning pipelines to convert non-numeric string representations (specifically in TotalCharges), execute domain-justified imputation, and enforce strict type safety.")
add_bullet("5. Statistical & Visual EDA: ", "Calculate descriptive statistics (central tendency, dispersion, quartiles, skewness) and generate high-resolution professional charts analyzing target churn distributions and feature interactions.")
add_bullet("6. Documentation & Reporting: ", "Synthesize empirical insights and technical methodologies into a standard industry report representing 30–35 hours of intensive analytics work.")

# ==================== 4. DATASET DESCRIPTION ====================
add_h1("3. Dataset Description")
add_p(
    "The dataset analyzed in this project is the IBM Sample Telco Customer Churn dataset. It contains 7,043 individual customer "
    "records, each characterized by 21 distinct attributes spanning demographics, subscribed services, account details, and billing metrics. "
    "The binary target variable, Churn, captures whether a customer left the company within the past month."
)

add_h2("3.1 Data Schema and Feature Taxonomy")
add_p("The 21 attributes are categorized into five core domains as detailed below:")

t_desc = doc.add_table(rows=6, cols=4)
t_desc.rows[0].cells[0].paragraphs[0].text = "Domain Category"
t_desc.rows[0].cells[1].paragraphs[0].text = "Feature Name"
t_desc.rows[0].cells[2].paragraphs[0].text = "Data Type"
t_desc.rows[0].cells[3].paragraphs[0].text = "Description & Value Range"

t_desc.rows[1].cells[0].paragraphs[0].text = "Target Variable"
t_desc.rows[1].cells[1].paragraphs[0].text = "Churn"
t_desc.rows[1].cells[2].paragraphs[0].text = "Categorical (Binary)"
t_desc.rows[1].cells[3].paragraphs[0].text = "Customer attrition status in last month ('Yes', 'No')"

t_desc.rows[2].cells[0].paragraphs[0].text = "Demographics"
t_desc.rows[2].cells[1].paragraphs[0].text = "gender, SeniorCitizen, Partner, Dependents"
t_desc.rows[2].cells[2].paragraphs[0].text = "Categorical / Binary Int"
t_desc.rows[2].cells[3].paragraphs[0].text = "Gender (Male/Female), Senior status (0/1), Partner status (Yes/No), Dependents (Yes/No)"

t_desc.rows[3].cells[0].paragraphs[0].text = "Subscribed Services"
t_desc.rows[3].cells[1].paragraphs[0].text = "PhoneService, MultipleLines, InternetService, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies"
t_desc.rows[3].cells[2].paragraphs[0].text = "Categorical (Multi-level)"
t_desc.rows[3].cells[3].paragraphs[0].text = "Telecom services portfolio (DSL, Fiber optic, No), online security add-ons, streaming entertainment options"

t_desc.rows[4].cells[0].paragraphs[0].text = "Account Details"
t_desc.rows[4].cells[1].paragraphs[0].text = "tenure, Contract, PaperlessBilling, PaymentMethod"
t_desc.rows[4].cells[2].paragraphs[0].text = "Integer / Categorical"
t_desc.rows[4].cells[3].paragraphs[0].text = "Tenure in months (0–72), contract duration (Month-to-month, 1 yr, 2 yr), payment method (Electronic check, etc.)"

t_desc.rows[5].cells[0].paragraphs[0].text = "Financial Charges"
t_desc.rows[5].cells[1].paragraphs[0].text = "MonthlyCharges, TotalCharges"
t_desc.rows[5].cells[2].paragraphs[0].text = "Float64"
t_desc.rows[5].cells[3].paragraphs[0].text = "Monthly bill amount ($18.25–$118.75) and cumulative historical total charges ($0.00–$8,684.80)"

style_table(t_desc)

# ==================== 5. DATA ACQUISITION METHOD ====================
add_h1("4. Data Acquisition Method")
add_p(
    "To ensure reproducibility, the raw dataset was acquired programmatically from a verified public repository using Python's standard "
    "networking interfaces (`urllib.request`). The dataset was downloaded into the project's raw data directory at `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`."
)

add_h2("4.1 Ingestion Script and Validation Code")
add_p("The following Python script illustrates the automated acquisition and schema validation procedure:")

add_code_block(
'''import urllib.request
import csv

url = "https://raw.githubusercontent.com/treselle-systems/customer_churn_analysis/master/WA_Fn-UseC_-Telco-Customer-Churn.csv"
save_path = r"data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Execute secure HTTP fetch
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    raw_data = response.read()
    with open(save_path, 'wb') as out_file:
        out_file.write(raw_data)

print("Dataset acquired successfully. Validating record count...")
with open(save_path, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)
    records = list(reader)

print(f"Ingested {len(records)} records across {len(header)} columns.")'''
)

# ==================== 6. TOOLS AND TECHNOLOGIES USED ====================
add_h1("5. Tools and Technologies Used")
add_p("The technical stack deployed throughout Week 1 incorporates industry-standard Data Science and Python libraries:")
add_bullet("Python 3.13 Runtime: ", "Core interpreter utilizing isolated virtual environment (.venv) to ensure dependency predictability.")
add_bullet("Pandas 3.0 & NumPy 2.5: ", "High-performance vectorized operations for data manipulation, cleaning, and descriptive statistics.")
add_bullet("Matplotlib 3.11 & Seaborn 0.13: ", "Static visualization rendering engine configured with non-interactive Agg backends for headless production charting.")
add_bullet("Scikit-Learn 1.9: ", "Preprocessing modules and metric evaluation tools for statistical modeling preparation.")
add_bullet("Jupyter Notebooks & Python Scripts: ", "Interactive experimentation environment (notebooks/customer_churn_eda.ipynb) paired with modular Python scripts (src/data_analysis.py, src/inspect_and_clean.py, src/eda_analysis.py).")

# ==================== 7. DATA INSPECTION ====================
add_h1("6. Data Inspection")
add_p(
    "Upon initial ingestion, comprehensive structural inspection was performed using Pandas methods including `df.head()`, `df.tail()`, "
    "`df.shape`, `df.columns`, `df.info()`, and `df.describe(include='all')`."
)

add_h2("6.1 Data Quality Audit Findings")
add_p("The initial audit identified critical data formatting nuances that required immediate remediation:")

t_audit = doc.add_table(rows=5, cols=4)
t_audit.rows[0].cells[0].paragraphs[0].text = "Inspection Dimension"
t_audit.rows[0].cells[1].paragraphs[0].text = "Raw Result"
t_audit.rows[0].cells[2].paragraphs[0].text = "Identified Issue"
t_audit.rows[0].cells[3].paragraphs[0].text = "Impact / Priority"

t_audit.rows[1].cells[0].paragraphs[0].text = "Explicit Missing Values"
t_audit.rows[1].cells[1].paragraphs[0].text = "0 NaNs reported"
t_audit.rows[1].cells[2].paragraphs[0].text = "Masked by blank whitespace strings in TotalCharges"
t_audit.rows[1].cells[3].paragraphs[0].text = "High - Prevents numerical calculation"

t_audit.rows[2].cells[0].paragraphs[0].text = "Whitespace Strings"
t_audit.rows[2].cells[1].paragraphs[0].text = "11 blank entries (' ')"
t_audit.rows[2].cells[2].paragraphs[0].text = "TotalCharges column stored as object/string data type"
t_audit.rows[2].cells[3].paragraphs[0].text = "High - Invalid string in numeric field"

t_audit.rows[3].cells[0].paragraphs[0].text = "Duplicate Rows"
t_audit.rows[3].cells[1].paragraphs[0].text = "0 duplicates"
t_audit.rows[3].cells[2].paragraphs[0].text = "No duplicate customerID entries found"
t_audit.rows[3].cells[3].paragraphs[0].text = "Low - Data uniqueness confirmed"

t_audit.rows[4].cells[0].paragraphs[0].text = "Data Type Alignment"
t_audit.rows[4].cells[1].paragraphs[0].text = "18 object, 2 int, 1 float"
t_audit.rows[4].cells[2].paragraphs[0].text = "TotalCharges parsed as object rather than float64"
t_audit.rows[4].cells[3].paragraphs[0].text = "High - Schema type mismatch"

style_table(t_audit)

# ==================== 8. DATA CLEANING AND PREPROCESSING ====================
add_h1("7. Data Cleaning and Preprocessing")
add_p(
    "To resolve the data quality findings, a systematic data cleaning workflow was executed. The `TotalCharges` column was converted to numeric "
    "using `pd.to_numeric(df['TotalCharges'], errors='coerce')`. Coercing invalid string entries to NaN successfully unmasked exactly 11 missing values."
)

add_h2("7.1 Implementation Code for Data Cleaning")
add_p("The standard cleaning routine implemented in `src/inspect_and_clean.py` is shown below:")

add_code_block(
'''import pandas as pd
import numpy as np

# Load raw CSV dataset
df = pd.read_csv("data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# 1. Convert TotalCharges to float64, coercing blank whitespace strings to NaN
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# 2. Identify coerced NaN records
missing_records = df[df['TotalCharges'].isna()]
print(f"Unmasked {len(missing_records)} missing TotalCharges entries.")

# 3. Impute 0.0 for new customers with tenure == 0
df['TotalCharges'] = df['TotalCharges'].fillna(0.0)

# 4. Enforce strict data types
df['tenure'] = df['tenure'].astype('int64')
df['MonthlyCharges'] = df['MonthlyCharges'].astype('float64')
df['TotalCharges'] = df['TotalCharges'].astype('float64')

# 5. Export cleaned dataset
df.to_csv("data/processed/customer_churn_cleaned.csv", index=False)
print("Cleaned dataset successfully written to data/processed/customer_churn_cleaned.csv")'''
)

# ==================== 9. RATIONALE BEHIND CLEANING DECISIONS ====================
add_h1("8. Rationale Behind Cleaning Decisions")
add_p(
    "A fundamental rule of modern data engineering is that data imputation must be grounded in domain logic rather than arbitrary mathematical convenience. "
    "Upon isolating the 11 records where `TotalCharges` was missing, cross-feature analysis revealed an exact pattern: all 11 records possessed a `tenure` of exactly `0` months."
)
add_p(
    "These 11 records represent newly onboarded customers who signed their service contracts during the current billing cycle but have not yet completed "
    "their first full month of service. Because they have completed zero months of service, their cumulative billed charge so far is exactly $0.00."
)

add_h2("8.1 Evaluation of Alternative Imputation Strategies")
add_bullet("Rejection of Row Deletion: ", "Deleting these 11 rows would result in unnecessary data loss and artificially bias the dataset by eliminating brand-new customer accounts from the analysis.")
add_bullet("Rejection of Mean/Median Imputation: ", "Imputing the overall column median ($1,394.55) or mean ($2,279.73) would introduce severe artificial noise, incorrectly assigning thousands of dollars of historical charges to new accounts with zero tenure.")
add_bullet("Selection of Zero Imputation ($0.00): ", "Setting TotalCharges = 0.00 perfectly satisfies business domain logic, aligns with tenure = 0, and preserves 100% of dataset records without data loss.")

# ==================== 10. EXPLORATORY DATA ANALYSIS ====================
add_h1("9. Exploratory Data Analysis (EDA)")
add_p(
    "Exploratory Data Analysis was conducted on the cleaned dataset (`data/processed/customer_churn_cleaned.csv`) to evaluate central tendency, "
    "dispersion, feature distributions, and bivariate relationships with customer churn."
)

add_h2("9.1 Summary Statistics for Numerical Variables")
add_p("The table below presents the descriptive statistical metrics calculated across the primary numerical variables:")

t_stats = doc.add_table(rows=4, cols=10)
headers_stats = ["Feature", "Mean", "Median", "Std Dev", "Min", "25% (Q1)", "50% (Q2)", "75% (Q3)", "Max", "Skewness"]
for i, h in enumerate(headers_stats):
    t_stats.rows[0].cells[i].paragraphs[0].text = h

t_stats.rows[1].cells[0].paragraphs[0].text = "tenure (mos)"
t_stats.rows[1].cells[1].paragraphs[0].text = "32.37"
t_stats.rows[1].cells[2].paragraphs[0].text = "29.00"
t_stats.rows[1].cells[3].paragraphs[0].text = "24.56"
t_stats.rows[1].cells[4].paragraphs[0].text = "0.00"
t_stats.rows[1].cells[5].paragraphs[0].text = "9.00"
t_stats.rows[1].cells[6].paragraphs[0].text = "29.00"
t_stats.rows[1].cells[7].paragraphs[0].text = "55.00"
t_stats.rows[1].cells[8].paragraphs[0].text = "72.00"
t_stats.rows[1].cells[9].paragraphs[0].text = "+0.24"

t_stats.rows[2].cells[0].paragraphs[0].text = "MonthlyCharges ($)"
t_stats.rows[2].cells[1].paragraphs[0].text = "64.76"
t_stats.rows[2].cells[2].paragraphs[0].text = "70.35"
t_stats.rows[2].cells[3].paragraphs[0].text = "30.09"
t_stats.rows[2].cells[4].paragraphs[0].text = "18.25"
t_stats.rows[2].cells[5].paragraphs[0].text = "35.50"
t_stats.rows[2].cells[6].paragraphs[0].text = "70.35"
t_stats.rows[2].cells[7].paragraphs[0].text = "89.85"
t_stats.rows[2].cells[8].paragraphs[0].text = "118.75"
t_stats.rows[2].cells[9].paragraphs[0].text = "-0.22"

t_stats.rows[3].cells[0].paragraphs[0].text = "TotalCharges ($)"
t_stats.rows[3].cells[1].paragraphs[0].text = "2,279.73"
t_stats.rows[3].cells[2].paragraphs[0].text = "1,394.55"
t_stats.rows[3].cells[3].paragraphs[0].text = "2,266.79"
t_stats.rows[3].cells[4].paragraphs[0].text = "0.00"
t_stats.rows[3].cells[5].paragraphs[0].text = "398.55"
t_stats.rows[3].cells[6].paragraphs[0].text = "1,394.55"
t_stats.rows[3].cells[7].paragraphs[0].text = "3,786.60"
t_stats.rows[3].cells[8].paragraphs[0].text = "8,684.80"
t_stats.rows[3].cells[9].paragraphs[0].text = "+0.96"

style_table(t_stats)

# ==================== 11. VISUALIZATIONS ====================
add_h1("10. Visualizations and Analytical Breakdowns")
add_p("To visually communicate data patterns, five professional charts were generated at 300 DPI high resolution and saved in `visualizations/`.")

# Viz 1
add_h2("10.1 Missing Values Analysis")
v1_file = os.path.join(viz_dir, "missing_values_analysis.png")
if os.path.exists(v1_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v1_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 1: Missing Values Count Before and After Data Cleaning")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Explanation: Figure 1 illustrates the comparative audit of missing values before and after executing the cleaning workflow. "
    "Prior to cleaning, TotalCharges contained 11 blank whitespace entries (' '). Coercing these entries unmasked the missing values, "
    "which were then zero-imputed based on tenure = 0 domain logic. Post-cleaning, all features exhibit 100% completeness (0 missing values)."
)

# Viz 2
add_h2("10.2 Customer Churn Distribution")
v2_file = os.path.join(viz_dir, "churn_distribution_detail.png")
if os.path.exists(v2_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v2_file, width=Inches(5.2))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 2: Customer Churn Distribution (Count and Percentage Breakdown)")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Explanation: Figure 2 displays the class distribution for the target variable Churn. The dataset comprises 5,174 retained customers (73.5%) "
    "and 1,869 churned customers (26.5%). This confirms a moderate class imbalance (~2.8:1 ratio), which must be addressed during predictive modeling "
    "via stratified sampling and evaluation metrics such as ROC-AUC and Precision-Recall."
)

# Viz 3
add_h2("10.3 Monthly Charges Distribution")
v3_file = os.path.join(viz_dir, "monthly_charges_distribution.png")
if os.path.exists(v3_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v3_file, width=Inches(5.5))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 3: Distribution of Customer Monthly Charges ($) with Reference Lines")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Explanation: Figure 3 depicts the distribution of monthly customer charges. The distribution is bimodal: a prominent peak occurs at $18–$25 "
    "(representing basic phone-only subscribers), followed by a broad plateau between $70 and $110 (representing high-tier fiber optic and multi-service subscribers). "
    "The overall mean monthly charge is $64.76 (red dashed line) and the median is $70.35 (green solid line)."
)

# Viz 4
add_h2("10.4 Customer Tenure Comparison by Churn Status")
v4_file = os.path.join(viz_dir, "tenure_vs_churn_boxplot.png")
if os.path.exists(v4_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v4_file, width=Inches(5.2))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 4: Customer Tenure Comparison Box Plot by Churn Status")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Explanation: Figure 4 highlights the strong inverse relationship between customer tenure and churn. Retained customers exhibit a median tenure "
    "of 38 months (interquartile range: 15–61 months), whereas churned customers exhibit a median tenure of only 10 months (interquartile range: 2–30 months). "
    "This confirms that customer vulnerability is heavily concentrated in the early months of service."
)

# Viz 5
add_h2("10.5 Correlation Heatmap")
v5_file = os.path.join(viz_dir, "correlation_heatmap.png")
if os.path.exists(v5_file):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(v5_file, width=Inches(5.2))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run("Figure 5: Correlation Heatmap of Numerical Features and Binary Churn Status")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    p_cap.paragraph_format.space_after = Pt(8)

add_p(
    "Explanation: Figure 5 presents the Pearson correlation matrix across numerical features and binary Churn status (1 = Yes, 0 = No). "
    "Tenure and TotalCharges exhibit a strong positive correlation (r = +0.826), as expected. Tenure displays a negative correlation with Churn (r = -0.352), "
    "reinforcing that longer customer tenure lowers churn probability. MonthlyCharges shows a positive correlation with Churn (r = +0.193)."
)

# ==================== 12. KEY INSIGHTS ====================
add_h1("11. Summary of Key Analytical Insights")
add_p("Based on the empirical findings, six core business insights emerge:")
add_bullet("1. Baseline Churn Rate (26.54%): ", "More than one in four customers leave the provider, establishing a urgent business mandate for proactive retention interventions.")
add_bullet("2. Early Customer Lifetime Risk: ", "Churn is heavily front-loaded. Churned customers have a median tenure of 10 months compared to 38 months for retained customers. Retention efforts must focus on the first 90–180 days.")
add_bullet("3. Contract Type Primary Lever: ", "Month-to-month contract customers churn at an alarming 42.71% (accounting for 88.5% of total churn), whereas two-year contract customers churn at only 2.83%. Converting month-to-month users to annual contracts is the most impactful retention strategy.")
add_bullet("4. Price Sensitivity & Fiber Optic Disconnect: ", "Churned customers pay higher mean monthly fees ($74.44 vs $61.27). Fiber Optic users churn at 41.89% (vs 18.96% for DSL), pointing to potential service quality or pricing dissatisfaction in high-tier plans.")
add_bullet("5. Payment Method Friction: ", "Customers using Electronic Check experience a 45.29% churn rate, compared to 15.24%–16.71% for automated credit card or bank transfer payments. Encouraging automated billing can substantially reduce churn.")
add_bullet("6. Service Protection Shield: ", "Subscribing to Tech Support (15.17% churn vs 41.64% without) or Online Security (14.61% churn vs 41.77% without) reduces churn by nearly 3x, highlighting the retention value of security add-ons.")

# ==================== 13. CHALLENGES ENCOUNTERED ====================
add_h1("12. Challenges Encountered and Resolutions")
add_p("During the execution of Week 1 deliverables, several technical and operational challenges were encountered:")
add_bullet("Silent Whitespace Values in Numeric Columns: ", "The raw CSV contained 11 blank space strings (' ') in TotalCharges rather than standard NaN nulls. Resolution: Utilized pd.to_numeric(..., errors='coerce') to systematically unmask and convert invalid strings.")
add_bullet("Headless Visualization Rendering: ", "Running automated Matplotlib scripts in headless virtual environments triggered GUI backend warnings. Resolution: Configured matplotlib.use('Agg') to force non-interactive PNG rendering.")
add_bullet("Class Imbalance Management: ", "The 73.5% vs 26.5% target distribution requires careful handling for ML modeling. Resolution: Documented requirement for stratified train-test splits and PR-AUC metric tracking in Week 2.")

# ==================== 14. CONCLUSION ====================
add_h1("13. Conclusion")
add_p(
    "The Week 1 milestones of the Customer Churn Analytics Project have been fully achieved. A clean, scalable repository architecture was established, "
    "the IBM Telco Customer Churn dataset was acquired and validated, silent data quality defects were resolved through domain-justified zero imputation, "
    "and thorough exploratory data analysis produced actionable commercial insights. The processed dataset saved at `data/processed/customer_churn_cleaned.csv` "
    "is now fully prepared for feature engineering and predictive machine learning."
)

# ==================== 15. FUTURE WORK ====================
add_h1("14. Future Work & Next Steps (Week 2 Roadmap)")
add_p("The upcoming phase (Week 2) will build directly upon the cleaned dataset and EDA insights to construct predictive ML models:")
add_bullet("Feature Engineering: ", "Create interaction terms (e.g. TotalCharges / tenure ratio, add-on service counts) and log-transform skewed numerical features.")
add_bullet("Categorical Encoding: ", "Apply One-Hot Encoding to nominal variables (Contract, PaymentMethod, InternetService) and binary encoding to demographic fields.")
add_bullet("Feature Scaling: ", "Apply StandardScaler or RobustScaler to numerical features (tenure, MonthlyCharges, TotalCharges) to normalize input scales.")
add_bullet("Baseline Model Training: ", "Train Logistic Regression, Decision Tree, Random Forest, and XGBoost classifiers using Stratified K-Fold Cross-Validation.")
add_bullet("Model Evaluation & Interpretation: ", "Evaluate models using ROC-AUC, Precision, Recall, F1-Score, and feature importance analyses (SHAP values).")

# Save Document
doc.save(report_path)
print(f"Professional Word document successfully updated and saved to: {report_path}")
