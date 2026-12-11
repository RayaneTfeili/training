import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "monthly_income": [2800, 4500, 3200, 2500, 6200, 3900],
    "monthly_expenses": [1800, 2500, 2100, 1900, 3000, 2200],
    "total_debt": [5000, 12000, 8000, 15000, 3000, 9000],
    "credit_score": [680, 750, 710, 620, 790, 720],
    "num_late_payments": [1, 0, 2, 5, 0, 1]
})

# ==========================================
# PROJECT 16: FEATURE ENGINEERING
# ==========================================

# OBJECTIVE:
# Create features that could be used by a credit scoring model.

# TASK 1:
# Create disposable_income:
# monthly_income - monthly_expenses


# TASK 2:
# Create debt_to_income:
# total_debt / (monthly_income * 12)


# TASK 3:
# Create savings_rate:
# disposable_income / monthly_income


# TASK 4:
# Create late_payment_flag:
# 1 if num_late_payments > 0, otherwise 0.


# TASK 5:
# Create a debt_category:
# Low Debt: debt_to_income < 0.2
# Medium Debt: 0.2 <= debt_to_income < 0.5
# High Debt: debt_to_income >= 0.5


# TASK 6:
# Calculate the average values of all engineered
# features.


# TASK 7:
# Identify customers with:
# - High Debt
# - At least 2 late payments


# BONUS:
# Create a final feature matrix containing only
# numerical features, ready for a Scikit-learn model.