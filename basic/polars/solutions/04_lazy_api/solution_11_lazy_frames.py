import polars as pl

df = pl.DataFrame({
    "customer_id": range(1, 1001),
    "income": [2000 + (i % 5000) for i in range(1000)],
    "credit_score": [600 + (i % 300) for i in range(1000)],
    "country": ["BE", "FR", "NL", "DE"] * 250,
})

lazy_query = (
    df.lazy()
    .filter(pl.col("income") > 4000)
    .select("customer_id", "income", "credit_score")
    .with_columns((pl.col("income") * 12).alias("annual_income"))
)
lazy_result = lazy_query.collect()

eager_result = (
    df.filter(pl.col("income") > 4000)
    .select("customer_id", "income", "credit_score")
    .with_columns((pl.col("income") * 12).alias("annual_income"))
)
assert eager_result.equals(lazy_result)

print("Lazy result:\n", lazy_result)
print(f"Eager and lazy results match ({lazy_result.height} rows).")