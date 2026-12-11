from pathlib import Path
from tempfile import TemporaryDirectory

import polars as pl


def extract(csv_path: Path) -> pl.LazyFrame:
    return pl.scan_csv(csv_path)


def transform(source: pl.LazyFrame) -> pl.LazyFrame:
    unique_customers = source.filter(pl.col("customer_id").is_not_null()).unique(
        subset=["customer_id"],
        keep="first",
        maintain_order=True,
    )
    return (
        unique_customers.with_columns(
            pl.col("income").fill_null(pl.col("income").mean())
        )
        .with_columns(
            (pl.col("income") * 12).alias("annual_income"),
            pl.when(pl.col("credit_score") < 650)
            .then(pl.lit("High Risk"))
            .when(pl.col("credit_score") <= 720)
            .then(pl.lit("Medium Risk"))
            .when(pl.col("credit_score") > 720)
            .then(pl.lit("Low Risk"))
            .otherwise(pl.lit("Unknown"))
            .alias("risk_category"),
        )
    )


def load(cleaned: pl.LazyFrame, parquet_path: Path) -> pl.DataFrame:
    cleaned.sink_parquet(parquet_path)
    return pl.read_parquet(parquet_path)


source_data = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 101, None, 105],
    "age": [25, 42, 35, 29, 25, 31, 51],
    "income": [2800, None, 3200, 2500, 2800, 4100, 6200],
    "country": ["BE", "FR", "BE", "NL", "BE", "FR", "FR"],
    "credit_score": [680, 750, 710, 620, 680, 690, 790],
})

with TemporaryDirectory() as temporary_directory:
    directory = Path(temporary_directory)
    csv_path = directory / "customers.csv"
    parquet_path = directory / "customers_cleaned.parquet"

    source_data.write_csv(csv_path)
    cleaned_data = load(transform(extract(csv_path)), parquet_path)

    duplicate_customer_ids = (
        cleaned_data.height - cleaned_data.get_column("customer_id").n_unique()
    )
    print(f"Rows: {cleaned_data.height}")
    print(f"Columns: {cleaned_data.width}")
    print("Null values by column:\n", cleaned_data.null_count())
    print(f"Duplicate customer IDs: {duplicate_customer_ids}")
    print("Cleaned data:\n", cleaned_data)