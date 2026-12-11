import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "income": [2800, 4500, 3200, 2500, 6200, 3900],
    "credit_score": [680, 750, 710, 620, 790, 720]
})

# ==========================================
# EXERCISE 06: WHEN / THEN / OTHERWISE
# ==========================================

# TASK 1:
# Create a column risk_category:
# credit_score < 650: "High Risk"
# credit_score between 650 and 720 inclusive: "Medium Risk"
# credit_score > 720: "Low Risk"


# TASK 2:
# Create an income_category:
# income < 3000: "Low Income"
# income between 3000 and 5000 inclusive: "Medium Income"
# income > 5000: "High Income"


# TASK 3:
# Create a boolean column high_income.
# True if income > 4000, otherwise False.


# TASK 4:
# Count the number of customers in each risk category.


# BONUS:
# Calculate the average income for each risk category.