import polars as pl

df = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "income": [2800, None, 3200, 2500, None, 3900],
    "age": [25, 42, None, 29, 51, 38],
    "credit_score": [680, 750, 710, None, 790, 720],
})

null_counts = df.null_count()
without_missing_income = df.filter(pl.col("income").is_not_null())
income_filled_with_mean = df.with_columns(
    pl.col("income").fill_null(pl.col("income").mean())
)
age_filled_with_zero = df.with_columns(pl.col("age").fill_null(0))
complete_income_and_score = df.filter(
    pl.col("income").is_not_null() & pl.col("credit_score").is_not_null()
)
rows_before = df.height
rows_after = complete_income_and_score.height

print("Null counts:\n", null_counts)
print("Rows with income:\n", without_missing_income)
print("Income nulls filled with its mean:\n", income_filled_with_mean)
print("Age nulls filled with zero:\n", age_filled_with_zero)
print("Rows with income and credit score:\n", complete_income_and_score)
print(f"Rows before cleaning: {rows_before}; after: {rows_after}")