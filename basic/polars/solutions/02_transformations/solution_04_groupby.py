import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "country": ["BE", "FR", "BE", "NL", "FR", "BE", "NL", "FR"],
    "income": [2800, 4500, 3200, 2500, 6200, 3900, 4100, 3300],
    "default": [0, 0, 1, 0, 0, 0, 1, 0],
})

customers_by_country = df.group_by("country", maintain_order=True).agg(
    pl.len().alias("customer_count")
)
average_income_by_country = df.group_by("country").agg(
    pl.col("income").mean().alias("average_income")
)
customers_and_defaults = df.group_by("country").agg(
    pl.len().alias("customer_count"),
    pl.col("default").sum().alias("default_count"),
)
country_summary = df.group_by("country").agg(
    pl.col("income").mean().alias("average_income"),
    pl.len().alias("customer_count"),
)
default_rate_by_country = df.group_by("country").agg(
    (
        pl.col("default").sum().cast(pl.Float64) / pl.len()
    ).alias("default_rate")
)

print("Customers by country:\n", customers_by_country)
print("Average income by country:\n", average_income_by_country)
print("Customers and defaults:\n", customers_and_defaults)
print("Country summary:\n", country_summary)
print("Default rate by country:\n", default_rate_by_country)