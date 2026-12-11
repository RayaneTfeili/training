import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "income": [2800, 4500, 3200, 2500, 6200, 3900],
    "credit_score": [680, 750, 710, 620, 790, 720],
})

categorized = df.with_columns(
    pl.when(pl.col("credit_score") < 650)
    .then(pl.lit("High Risk"))
    .when(pl.col("credit_score") <= 720)
    .then(pl.lit("Medium Risk"))
    .otherwise(pl.lit("Low Risk"))
    .alias("risk_category"),
    pl.when(pl.col("income") < 3000)
    .then(pl.lit("Low Income"))
    .when(pl.col("income") <= 5000)
    .then(pl.lit("Medium Income"))
    .otherwise(pl.lit("High Income"))
    .alias("income_category"),
    (pl.col("income") > 4000).alias("high_income"),
)

risk_category_counts = categorized.group_by("risk_category").agg(
    pl.len().alias("customer_count")
)
average_income_by_risk = categorized.group_by("risk_category").agg(
    pl.col("income").mean().alias("average_income")
)

print(categorized)
print("Customers per risk category:\n", risk_category_counts)
print("Average income per risk category:\n", average_income_by_risk)