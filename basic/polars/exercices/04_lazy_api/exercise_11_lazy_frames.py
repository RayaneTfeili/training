import polars as pl

df = pl.DataFrame({
    "customer_id": range(1, 1001),
    "income": [2000 + (i % 5000) for i in range(1000)],
    "credit_score": [600 + (i % 300) for i in range(1000)],
    "country": ["BE", "FR", "NL", "DE"] * 250
})

# ==========================================
# EXERCISE 11: LAZY API
# ==========================================

# TASK 1:
# Convert the DataFrame into a LazyFrame.


# TASK 2:
# Filter customers whose income exceeds 4000.


# TASK 3:
# Select only customer_id, income and credit_score.


# TASK 4:
# Add a new column annual_income.


# TASK 5:
# Execute the query using collect().


# BONUS:
# Compare eager execution with lazy execution.