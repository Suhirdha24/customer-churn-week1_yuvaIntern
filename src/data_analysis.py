"""
Customer Churn Data Analysis Module

This module contains utility functions for loading, cleaning, 
analyzing, and visualizing customer churn dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def load_data(file_path: str) -> pd.DataFrame:
    """Load dataset from specified CSV file path."""
    return pd.read_csv(file_path)


def summarize_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Return summary of missing values in the dataframe."""
    missing = df.isnull().sum()
    percent = (df.isnull().sum() / len(df)) * 100
    missing_df = pd.concat([missing, percent], axis=1, keys=['Total', 'Percent'])
    return missing_df[missing_df['Total'] > 0]


if __name__ == "__main__":
    print("Customer Churn Data Analysis module initialized successfully.")
