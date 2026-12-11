import polars as pl

customers = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "country": ["BE", "FR", "BE", "NL", "FR"],
    "income": [2800, 4500, 3200, 2500, 6200]
})

loans = pl.DataFrame({
    "loan_id": [1, 2, 3, 4, 5, 6],
    "customer_id": [101, 101, 102, 103, 105, 106],
    "loan_amount": [5000, 2000, 10000, 7000, 15000, 3000]
})

# ==========================================
# EXERCISE 08: JOINS
# ==========================================

# TASK 1:
# Perform an inner join between customers and loans
# using customer_id.


# TASK 2:
# Perform a left join.


# TASK 3:
# Identify loans associated with customers missing
# from the customers dataset.


# TASK 4:
# Calculate the total loan amount per customer.


# TASK 5:
# Calculate the average loan amount per country.


# BONUS:
# Identify customers with no associated loans.