import polars as pl

loans = pl.DataFrame({
    "loan_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "loan_amount": [5000, 12000, 8000, 15000, 3000, 20000, 7000, 11000],
    "interest_rate": [0.05, 0.07, 0.06, 0.09, 0.04, 0.08, 0.05, 0.07],
    "credit_score": [720, 650, 710, 580, 790, 620, 740, 680],
    "default": [0, 0, 0, 1, 0, 1, 0, 0]
})

# ==========================================
# PROJECT 14: CREDIT RISK ANALYSIS
# ==========================================

# OBJECTIVE:
# Analyze a portfolio of loans using Polars.

# TASK 1:
# Calculate the total outstanding loan amount.


# TASK 2:
# Calculate the average interest rate.


# TASK 3:
# Calculate the default rate of the portfolio.


# TASK 4:
# Create three credit score segments:
# Low: credit_score < 650
# Medium: 650 <= credit_score < 720
# High: credit_score >= 720


# TASK 5:
# Calculate the default rate for each segment.


# TASK 6:
# Calculate the total loan amount exposed to default.


# TASK 7:
# Identify the segment with the highest default rate.


# BONUS:
# Build a summary DataFrame containing:
# - Number of loans
# - Total loan amount
# - Average interest rate
# - Default rate
# Grouped by credit score segment.