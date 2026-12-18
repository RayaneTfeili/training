import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106, 107],
    "country": ["BE", "FR", "BE", "NL", "FR", "BE", "NL"],
    "income": [2800, 4500, 3200, 2500, 6200, 3900, 4100]
})

# ==========================================
# EXERCISE 07: SORT & UNIQUE
# ==========================================

# TASK 1:
# Sort customers by income in descending order.


# TASK 2:
# Return the three customers with the highest income.


# TASK 3:
# Return all unique countries.


# TASK 4:
# Count the number of unique countries.


# TASK 5:
# Sort by country alphabetically, then income descending.


# BONUS:
# Return the highest-income customer in each country.