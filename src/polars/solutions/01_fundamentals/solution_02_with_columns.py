import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "monthly_income": [2800, 4500, 3200, 2500, 6200],
    "monthly_expenses": [1800, 2500, 2100, 1900, 3000],
    "credit_score": [680, 750, 710, 620, 790],
})

monthly_income = pl.col("monthly_income")
disposable_income = monthly_income - pl.col("monthly_expenses")

# Build all derived columns in one expression without depending on aliases
# created by another expression in the same with_columns call.
result = df.with_columns(
    (monthly_income * 12).alias("annual_income"),
    disposable_income.alias("disposable_income"),
    (disposable_income / monthly_income).round(2).alias("savings_rate"),
    (monthly_income * 0.75).alias("income_after_tax"),
)

print(result)