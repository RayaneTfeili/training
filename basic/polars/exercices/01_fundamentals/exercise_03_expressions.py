import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "income": [2800, 4500, 3200, 2500, 6200],
    "credit_score": [680, 750, 710, 620, 790]
})

# ==========================================
# EXERCISE 03: EXPRESSIONS
# ==========================================

# TASK 1:
# Calculate the average income.


# TASK 2:
# Calculate the maximum and minimum credit score.


# TASK 3:
# Calculate the median income.


# TASK 4:
# Calculate the standard deviation of income.


# TASK 5:
# Return a DataFrame containing:
# - Average income
# - Maximum income
# - Minimum income
# - Average credit score


# BONUS:
# Calculate all statistics in a single select() expression.