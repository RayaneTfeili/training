import polars as pl

df = pl.DataFrame({
    "date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07"
    ],
    "daily_transactions": [120, 150, 90, 180, 200, 170, 220],
    "daily_volume": [15000, 18000, 11000, 21000, 25000, 22000, 28000]
})

# ==========================================
# EXERCISE 10: TIME SERIES
# ==========================================

# TASK 1:
# Convert date from String to Date.


# TASK 2:
# Extract the day of the week.


# TASK 3:
# Calculate the average daily transaction volume.


# TASK 4:
# Calculate the daily difference in transaction volume
# compared with the previous day.


# TASK 5:
# Calculate a rolling 3-day average of daily_transactions.


# BONUS:
# Calculate cumulative transaction volume over time.