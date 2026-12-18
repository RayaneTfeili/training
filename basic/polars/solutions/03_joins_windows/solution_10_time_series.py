import polars as pl

df = pl.DataFrame({
    "date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07",
    ],
    "daily_transactions": [120, 150, 90, 180, 200, 170, 220],
    "daily_volume": [15000, 18000, 11000, 21000, 25000, 22000, 28000],
})

time_series = (
    df.with_columns(pl.col("date").str.to_date("%Y-%m-%d"))
    .sort("date")
    .with_columns(
        pl.col("date").dt.weekday().alias("iso_weekday"),
        pl.col("daily_volume").diff().alias("volume_change_from_previous_day"),
        pl.col("daily_transactions")
        .rolling_mean(window_size=3)
        .alias("transactions_rolling_3_day_average"),
        pl.col("daily_volume").cum_sum().alias("cumulative_volume"),
    )
)
average_daily_volume = df.select(
    pl.col("daily_volume").mean().alias("average_daily_volume")
)

print("Average daily volume:\n", average_daily_volume)
print("Time series (ISO weekday: Monday=1 through Sunday=7):\n", time_series)