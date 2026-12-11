import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "income": [2800, 4500, 3200, 2500, 6200, 3900],
    "credit_score": [680, 750, 710, 620, 790, 720],
    "country": ["BE", "FR", "BE", "NL", "FR", "BE"],
    "age": [25, 42, 35, 29, 51, 38],
})
lazy_df = df.lazy()

filtered_customers = (
    lazy_df.filter(pl.col("credit_score") > 700)
    .select("customer_id", "income", "credit_score")
)

# Explicit segment boundaries make the grouping reproducible.
income_by_credit_segment = (
    lazy_df.with_columns(
        pl.when(pl.col("credit_score") < 650)
        .then(pl.lit("Low"))
        .when(pl.col("credit_score") < 720)
        .then(pl.lit("Medium"))
        .otherwise(pl.lit("High"))
        .alias("credit_score_category")
    )
    .group_by("credit_score_category")
    .agg(pl.col("income").mean().alias("average_income"))
)

optimized_plan = filtered_customers.explain(optimized=True)
unoptimized_plan = filtered_customers.explain(optimized=False)

print("Filtered customers:\n", filtered_customers.collect())
print("Average income by credit score category:\n", income_by_credit_segment.collect())
print("Optimized query plan:\n", optimized_plan)
print("Unoptimized query plan:\n", unoptimized_plan)
print(
    "Predicate pushdown applies filters earlier; projection pushdown reads "
    "only required columns. Both can reduce intermediate data and work."
)