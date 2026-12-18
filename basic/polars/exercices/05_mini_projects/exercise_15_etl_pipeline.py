import polars as pl

# ==========================================
# PROJECT 15: ETL PIPELINE
# ==========================================

# OBJECTIVE:
# Build a small ETL pipeline using Polars.

# EXTRACT:
# TASK 1:
# Create a CSV file containing customer information:
# customer_id, age, income, country, credit_score.


# TASK 2:
# Read the CSV file using scan_csv().


# TRANSFORM:
# TASK 3:
# Remove rows with missing customer_id.


# TASK 4:
# Handle missing income values.


# TASK 5:
# Remove duplicate customer records.


# TASK 6:
# Create an annual_income column.


# TASK 7:
# Create a risk_category column based on credit_score.


# LOAD:
# TASK 8:
# Save the cleaned dataset as Parquet.


# TASK 9:
# Read the resulting Parquet file and validate:
# - Number of rows
# - Number of columns
# - Missing values
# - Duplicate customer IDs


# BONUS:
# Organize your code into three functions:
# extract(), transform(), load().