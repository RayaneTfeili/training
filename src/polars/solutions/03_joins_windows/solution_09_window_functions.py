import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "country": ["BE", "BE", "FR", "FR", "NL", "NL"],
    "income": [2800, 4500, 3200, 6200, 2500, 3900],
})

with_windows = df.with_columns(
    pl.col("income").mean().over("country").alias("country_average_income"),
    pl.col("income")
    .rank(method="dense", descending=True)
    .over("country")
    .alias("income_rank_in_country"),
    (
        pl.col("income") / pl.col("income").sum().over("country") * 100
    ).alias("country_income_share_percent"),
)
with_windows = with_windows.with_columns(
    (pl.col("income") - pl.col("country_average_income")).alias(
        "income_vs_country_average"
    )
)
highest_income_per_country = with_windows.filter(
    pl.col("income") == pl.col("income").max().over("country")
)

print("Window calculations:\n", with_windows)
print("Highest-income customer(s) per country:\n", highest_income_per_country)