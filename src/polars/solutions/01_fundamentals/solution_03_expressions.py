import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "income": [2800, 4500, 3200, 2500, 6200],
    "credit_score": [680, 750, 710, 620, 790],
})

average_income = df.select(pl.col("income").mean().alias("average_income"))
credit_score_range = df.select(
    pl.col("credit_score").max().alias("maximum_credit_score"),
    pl.col("credit_score").min().alias("minimum_credit_score"),
)
median_income = df.select(pl.col("income").median().alias("median_income"))
income_std_dev = df.select(pl.col("income").std().alias("income_std_dev"))

all_statistics = df.select(
    pl.col("income").mean().alias("average_income"),
    pl.col("income").max().alias("maximum_income"),
    pl.col("income").min().alias("minimum_income"),
    pl.col("credit_score").mean().alias("average_credit_score"),
)

print("Average income:\n", average_income)
print("Credit score range:\n", credit_score_range)
print("Median income:\n", median_income)
print("Income standard deviation:\n", income_std_dev)
print("All statistics:\n", all_statistics)