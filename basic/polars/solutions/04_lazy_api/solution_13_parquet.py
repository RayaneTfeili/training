from pathlib import Path
from tempfile import TemporaryDirectory

import polars as pl

df = pl.DataFrame({
    "customer_id": range(1, 1001),
    "income": [2000 + (i % 5000) for i in range(1000)],
    "credit_score": [600 + (i % 300) for i in range(1000)],
    "country": ["BE", "FR", "NL", "DE"] * 250,
})

with TemporaryDirectory() as temporary_directory:
    directory = Path(temporary_directory)
    csv_path = directory / "customers.csv"
    parquet_path = directory / "customers.parquet"

    df.write_csv(csv_path)
    csv_data = pl.read_csv(csv_path)
    csv_data.write_parquet(parquet_path)
    parquet_data = pl.read_parquet(parquet_path)
    filtered_parquet_data = (
        pl.scan_parquet(parquet_path)
        .filter(pl.col("income") > 6000)
        .select("customer_id", "income", "credit_score")
        .collect()
    )

    csv_size = csv_path.stat().st_size
    parquet_size = parquet_path.stat().st_size

    assert csv_data.equals(df)
    assert parquet_data.equals(df)
    print(f"CSV round trip: {csv_data.shape}")
    print(f"Parquet round trip: {parquet_data.shape}")
    print(f"Filtered lazy Parquet result: {filtered_parquet_data.shape}")
    print(f"CSV size: {csv_size:,} bytes")
    print(f"Parquet size: {parquet_size:,} bytes")
    print(
        "Parquet is columnar and supports efficient column projection and "
        "predicate pushdown, which suit analytical scans."
    )