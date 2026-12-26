# ==========================================
# PROJECT: MUSIC DATA ANALYSIS
# STAGE 1: DATA UNDERSTANDING
# ==========================================

import pandas as pd

# Load dataset
df = pd.read_csv("data/music_project_en.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Display dataset dimensions
print("DATASET DIMENSIONS")
print(df.shape)

# Display first 5 rows
print("\nFIRST 5 ROWS")
print(df.head())

# Display column information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Calculate percentage of missing values
print("\nPERCENTAGE OF MISSING VALUES")
print((df.isnull().sum() / len(df)) * 100)

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())