import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "country": ["BE", "FR", "BE", "NL", "FR", "BE", "NL", "FR"],
    "income": [2800, 4500, 3200, 2500, 6200, 3900, 4100, 3300],
    "default": [0, 0, 1, 0, 0, 0, 1, 0]
})

# ==========================================
# EXERCISE 04: GROUP BY
# ==========================================

# TASK 1:
# Group customers by country.


# TASK 2:
# Calculate the average income per country.


# TASK 3:
# Count the number of customers per country.


# TASK 4:
# Calculate the total number of defaults per country.


# TASK 5:
# Calculate the average income AND number of customers
# in a single group_by() operation.


# BONUS:
# Calculate the default rate per country.
# Default rate = number of defaults / number of customers.