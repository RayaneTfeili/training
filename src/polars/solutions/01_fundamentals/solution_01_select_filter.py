import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "age": [25, 42, 35, 29, 51, 38],
    "income": [2800, 4500, 3200, 2500, 6200, 3900],
    "credit_score": [680, 750, 710, 620, 790, 720],
    "default": [0, 0, 0, 1, 0, 0],
})

selected_columns = df.select("customer_id", "income", "credit_score")
income_over_3000 = df.filter(pl.col("income") > 3000)
good_score_and_under_40 = df.filter(
    (pl.col("credit_score") > 700) & (pl.col("age") < 40)
)
defaulted_customers = df.filter(pl.col("default") == 1)
customer_count = df.select(pl.len().alias("customer_count"))
combined_filter = df.filter(
    (pl.col("income") > 3000)
    & (pl.col("credit_score") > 700)
    & (pl.col("default") == 0)
)

print("Selected columns:\n", selected_columns)
print("Income over 3000:\n", income_over_3000)
print("Score over 700 and age under 40:\n", good_score_and_under_40)
print("Defaulted customers:\n", defaulted_customers)
print("Customer count:\n", customer_count)
print("Combined filter:\n", combined_filter)