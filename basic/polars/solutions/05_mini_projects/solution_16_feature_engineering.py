import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "monthly_income": [2800, 4500, 3200, 2500, 6200, 3900],
    "monthly_expenses": [1800, 2500, 2100, 1900, 3000, 2200],
    "total_debt": [5000, 12000, 8000, 15000, 3000, 9000],
    "credit_score": [680, 750, 710, 620, 790, 720],
    "num_late_payments": [1, 0, 2, 5, 0, 1],
})

monthly_income = pl.col("monthly_income")
disposable_income = monthly_income - pl.col("monthly_expenses")
engineered = df.with_columns(
    disposable_income.alias("disposable_income"),
    pl.when(monthly_income != 0)
    .then(pl.col("total_debt") / (monthly_income * 12))
    .otherwise(None)
    .alias("debt_to_income"),
    pl.when(monthly_income != 0)
    .then(disposable_income / monthly_income)
    .otherwise(None)
    .alias("savings_rate"),
    (pl.col("num_late_payments") > 0)
    .cast(pl.Int8)
    .alias("late_payment_flag"),
)
engineered = engineered.with_columns(
    pl.when(pl.col("debt_to_income") < 0.2)
    .then(pl.lit("Low Debt"))
    .when(pl.col("debt_to_income") < 0.5)
    .then(pl.lit("Medium Debt"))
    .otherwise(pl.lit("High Debt"))
    .alias("debt_category")
)

numeric_features = [
    "disposable_income",
    "debt_to_income",
    "savings_rate",
    "late_payment_flag",
]
feature_averages = engineered.select(
    pl.col(numeric_features).mean()
)
high_debt_customers = engineered.filter(
    (pl.col("debt_category") == "High Debt")
    & (pl.col("num_late_payments") >= 2)
)
feature_matrix = engineered.select(
    "monthly_income",
    "monthly_expenses",
    "total_debt",
    "credit_score",
    "num_late_payments",
    *numeric_features,
)

print("Engineered features:\n", engineered)
print("Average engineered features:\n", feature_averages)
print("High debt and at least two late payments:\n", high_debt_customers)
print("Numeric-only feature matrix:\n", feature_matrix)