import polars as pl

# DATASET
df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "age": [25, 42, 35, 29, 51, 38],
    "income": [2800, 4500, 3200, 2500, 6200, 3900],
    "credit_score": [680, 750, 710, 620, 790, 720],
    "default": [0, 0, 0, 1, 0, 0]
})

# ==========================================
# EXERCISE 01: SELECT & FILTER
# ==========================================

# TASK 1:
# Display only the following columns:
# customer_id, income, credit_score


# TASK 2:
# Filter customers whose income is greater than 3000.


# TASK 3:
# Filter customers whose credit_score is above 700
# AND whose age is below 40.


# TASK 4:
# Return customers who have defaulted (default = 1).


# TASK 5:
# Count the number of customers in the dataset.


# BONUS:
# Combine multiple conditions in a single filter.