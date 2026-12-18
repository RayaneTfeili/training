import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "income": [2800, None, 3200, 2500, None, 3900],
    "age": [25, 42, None, 29, 51, 38],
    "credit_score": [680, 750, 710, None, 790, 720]
})

# ==========================================
# EXERCISE 05: NULL VALUES
# ==========================================

# TASK 1:
# Count the number of null values in each column.


# TASK 2:
# Remove rows where income is null.


# TASK 3:
# Replace missing income values with the average income.


# TASK 4:
# Replace missing age values with 0.


# TASK 5:
# Keep only rows where income AND credit_score are not null.


# BONUS:
# Compare the number of rows before and after cleaning.