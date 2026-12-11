import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "country": ["BE", "BE", "FR", "FR", "NL", "NL"],
    "income": [2800, 4500, 3200, 6200, 2500, 3900]
})

# ==========================================
# EXERCISE 09: WINDOW FUNCTIONS
# ==========================================

# TASK 1:
# Calculate the average income per country.
# Keep the original rows (do not aggregate them away).


# TASK 2:
# Calculate each customer's income relative to
# their country's average income.


# TASK 3:
# Rank customers by income within their country.


# TASK 4:
# Calculate the percentage of country income
# represented by each customer.


# BONUS:
# Identify the highest-income customer in each country
# using a window expression.