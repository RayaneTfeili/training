import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106, 107],
    "country": ["BE", "FR", "BE", "NL", "FR", "BE", "NL"],
    "income": [2800, 4500, 3200, 2500, 6200, 3900, 4100],
})

by_income_descending = df.sort("income", descending=True)
top_three = by_income_descending.head(3)
unique_countries = df.select(pl.col("country").unique().sort())
unique_country_count = df.select(
    pl.col("country").n_unique().alias("unique_country_count")
)
by_country_and_income = df.sort(
    ["country", "income"], descending=[False, True]
)
highest_income_per_country = (
    by_country_and_income.unique(
        subset=["country"], keep="first", maintain_order=True
    )
)

print("Income descending:\n", by_income_descending)
print("Top three customers:\n", top_three)
print("Unique countries:\n", unique_countries)
print("Unique country count:\n", unique_country_count)
print("Country then income descending:\n", by_country_and_income)
print("Highest-income customer per country:\n", highest_income_per_country)