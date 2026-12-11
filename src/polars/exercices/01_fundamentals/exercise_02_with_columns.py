import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "monthly_income": [2800, 4500, 3200, 2500, 6200],
    "monthly_expenses": [1800, 2500, 2100, 1900, 3000],
    "credit_score": [680, 750, 710, 620, 790]
})

# ==========================================
# EXERCISE 02: WITH_COLUMNS
# ==========================================

# TASK 1:
# Create a new column called annual_income.
# annual_income = monthly_income * 12


# TASK 2:
# Create a column called disposable_income.
# disposable_income = monthly_income - monthly_expenses


# TASK 3:
# Create a column called savings_rate.
# savings_rate = disposable_income / monthly_income


# TASK 4:
# Round savings_rate to 2 decimal places.


# TASK 5:
# Create a column called income_after_tax.
# Assume a simplified flat tax rate of 25%.


# BONUS:
# Create all five columns in a single with_columns() call.