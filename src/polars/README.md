polars/exercices
│
├── 01_fundamentals/
│   ├── exercise_01_select_filter.py
│   ├── exercise_02_with_columns.py
│   └── exercise_03_expressions.py
│
├── 02_transformations/
│   ├── exercise_04_groupby.py
│   ├── exercise_05_nulls.py
│   ├── exercise_06_conditionals.py
│   └── exercise_07_sort_unique.py
│
├── 03_joins_windows/
│   ├── exercise_08_joins.py
│   ├── exercise_09_window_functions.py
│   └── exercise_10_time_series.py
│
├── 04_lazy_api/
│   ├── exercise_11_lazy_frames.py
│   ├── exercise_12_optimization.py
│   └── exercise_13_parquet.py
│
└── 05_mini_projects/
    ├── exercise_14_credit_risk.py
    ├── exercise_15_etl_pipeline.py
    └── exercise_16_feature_engineering.py



# 🐻 Polars Cheat Sheet – Python

A practical reference for working with **Polars**, a fast DataFrame library for Python, particularly useful for data engineering, analytics and large-scale data processing.

---

## 1. Import & DataFrame creation

```python
import polars as pl

# Create a DataFrame
df = pl.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "income": [2500, 4000, 3200, 5000],
    "credit_score": [650, 720, 680, 780],
    "country": ["BE", "FR", "BE", "NL"]
})
```

### Eager vs Lazy API

| Eager | Lazy |
|---|---|
| Executes operations immediately | Builds a query plan first |
| Returns a DataFrame | Returns a LazyFrame |
| Useful for small datasets and quick analysis | Useful for optimization and larger pipelines |

```python
# Eager execution
df = pl.read_csv("customers.csv")

# Lazy execution
lf = pl.scan_csv("customers.csv")

# Execute the query
result = (
    lf
    .filter(pl.col("income") > 3000)
    .select(["customer_id", "income"])
    .collect()
)
```

**Important distinction:**
- Eager = execute immediately.
- Lazy = build the query plan, execute later.
- Streaming = process data in batches to reduce memory usage.

---

## 2. Reading & Writing Data

```python
# CSV
df = pl.read_csv("data.csv")
lf = pl.scan_csv("data.csv")

# Parquet
df = pl.read_parquet("data.parquet")
lf = pl.scan_parquet("data.parquet")

# Write files
df.write_csv("output.csv")
df.write_parquet("output.parquet")
```

**Best practice:** Prefer Parquet for analytical pipelines when possible. It is column-oriented and supports efficient reads.

---

## 3. DataFrame inspection

```python
df.head()
df.tail()
df.shape
df.columns
df.schema
df.dtypes
df.describe()

df.null_count()
df.is_empty()
```

For LazyFrames:

```python
lf.collect_schema()
lf.explain()
```

---

## 4. Selecting columns – `select()`

Select specific columns or calculate expressions.

```python
# Select columns
df.select(["customer_id", "income"])

# Select one column
df.select(pl.col("income"))

# Select multiple columns
df.select(
    pl.col("income"),
    pl.col("credit_score")
)

# Select columns by data type
df.select(pl.col(pl.Int64))

# Select all columns except one
df.select(pl.exclude("country"))
```

---

## 5. Filtering rows – `filter()`

```python
# Simple condition
df.filter(pl.col("income") > 3000)

# Multiple conditions (AND)
df.filter(
    (pl.col("income") > 3000) &
    (pl.col("credit_score") >= 700)
)

# OR condition
df.filter(
    (pl.col("country") == "BE") |
    (pl.col("country") == "FR")
)

# NOT condition
df.filter(~(pl.col("country") == "BE"))

# Filter using a list
df.filter(pl.col("country").is_in(["BE", "FR"]))
```

**Remember:**
- `&` = AND
- `|` = OR
- `~` = NOT

Use parentheses around each condition.

---

## 6. Creating & modifying columns – `with_columns()`

```python
# Create a new column
df = df.with_columns(
    (pl.col("income") * 12).alias("annual_income")
)

# Create multiple columns
df = df.with_columns(
    (pl.col("income") * 12).alias("annual_income"),
    (pl.col("income") - 1500).alias("disposable_income")
)

# Modify an existing column
df = df.with_columns(
    pl.col("income").round(0)
)

# Rename a column
df = df.rename({"income": "monthly_income"})
```

### Important: `alias()`

`alias()` assigns a name to an expression. It does not create a column by itself.

```python
# Create a boolean column
df = df.with_columns(
    (pl.col("credit_score") >= 700).alias("high_credit_score")
)
```

---

## 7. Conditional expressions – `when / then / otherwise`

Equivalent to an IF / ELSE statement.

```python
df = df.with_columns(
    pl.when(pl.col("credit_score") >= 750)
    .then(pl.lit("Low Risk"))
    .when(pl.col("credit_score") >= 650)
    .then(pl.lit("Medium Risk"))
    .otherwise(pl.lit("High Risk"))
    .alias("risk_category")
)
```

Another example:

```python
df = df.with_columns(
    pl.when(pl.col("income") >= 4000)
    .then(pl.lit("High Income"))
    .otherwise(pl.lit("Standard Income"))
    .alias("income_category")
)
```

---

## 8. Aggregations

Common aggregation functions:

```python
pl.col("income").sum()
pl.col("income").mean()
pl.col("income").median()
pl.col("income").min()
pl.col("income").max()
pl.col("income").std()
pl.col("income").count()
pl.col("income").n_unique()
pl.len()
```

Example:

```python
df.select(
    pl.col("income").mean().alias("avg_income"),
    pl.col("income").max().alias("max_income"),
    pl.col("income").min().alias("min_income"),
    pl.len().alias("total_customers")
)
```

---

## 9. GroupBy – `group_by()`

Aggregate data by one or multiple categories.

```python
# Average income by country
df.group_by("country").agg(
    pl.col("income").mean().alias("avg_income")
)

# Multiple aggregations
df.group_by("country").agg(
    pl.col("income").mean().alias("avg_income"),
    pl.col("income").max().alias("max_income"),
    pl.len().alias("customer_count")
)

# Group by multiple columns
df.group_by(["country", "risk_category"]).agg(
    pl.col("income").mean().alias("avg_income")
)
```

### Calculate a default rate

If `default` is a Boolean column:

```python
df.group_by("country").agg(
    pl.col("default").mean().alias("default_rate")
)
```

A Boolean column is converted to 1 (True) and 0 (False) when averaged.

---

## 10. Sorting & Unique values

```python
# Sort ascending
df.sort("income")

# Sort descending
df.sort("income", descending=True)

# Sort by multiple columns
df.sort(
    ["country", "income"],
    descending=[False, True]
)

# Remove duplicates
df.unique()

# Unique values in one column
df["country"].unique()

# Number of unique values
df.select(pl.col("country").n_unique())
```

---

## 11. Handling missing values – NULL

```python
# Count null values
df.null_count()

# Remove rows containing null values
df.drop_nulls()

# Remove nulls from a specific column
df.drop_nulls(subset=["income"])

# Replace nulls with zero
df.with_columns(
    pl.col("income").fill_null(0)
)

# Replace nulls with the column mean
df.with_columns(
    pl.col("income").fill_null(
        pl.col("income").mean()
    )
)
```

**Important:** `null` and `NaN` are not the same thing. Use `fill_nan()` for floating-point NaN values.

---

## 12. Joins

Combine two DataFrames using a common key.

```python
# Inner join
df.join(other_df, on="customer_id", how="inner")

# Left join
df.join(other_df, on="customer_id", how="left")

# Full join
df.join(other_df, on="customer_id", how="full")

# Join with different key names
df.join(
    other_df,
    left_on="customer_id",
    right_on="client_id",
    how="left"
)
```

Common join types:

| Join | Description |
|---|---|
| `inner` | Keeps matching rows only |
| `left` | Keeps all rows from the left DataFrame |
| `full` | Keeps all rows from both DataFrames |
| `semi` | Keeps left rows with a match |
| `anti` | Keeps left rows without a match |

---

## 13. Window functions – `over()`

Calculate aggregations within groups without collapsing the rows.

```python
# Average income by country for every customer
df = df.with_columns(
    pl.col("income")
    .mean()
    .over("country")
    .alias("avg_income_country")
)
```

### Ranking within groups

```python
df = df.with_columns(
    pl.col("income")
    .rank(descending=True)
    .over("country")
    .alias("income_rank_country")
)
```

Useful for customer segmentation and ranking.

---

## 14. Date & Time operations

```python
# Convert a string to Date
df = df.with_columns(
    pl.col("date").str.to_date()
)

# Extract year and month
df = df.with_columns(
    pl.col("date").dt.year().alias("year"),
    pl.col("date").dt.month().alias("month")
)

# Date difference
df = df.with_columns(
    (pl.col("end_date") - pl.col("start_date"))
    .dt.total_days()
    .alias("duration_days")
)
```

### Time-series operations

```python
# Difference between consecutive rows
df = df.with_columns(
    pl.col("balance").diff().alias("balance_change")
)

# Rolling average
df = df.with_columns(
    pl.col("balance")
    .rolling_mean(window_size=3)
    .alias("rolling_avg")
)

# Cumulative sum
df = df.with_columns(
    pl.col("balance").cum_sum().alias("cumulative_balance")
)
```

For time-series operations, make sure your data is sorted by date first.

---

## 15. Useful string operations

```python
# Convert to uppercase
df.with_columns(
    pl.col("country").str.to_uppercase()
)

# Convert to lowercase
df.with_columns(
    pl.col("country").str.to_lowercase()
)

# Remove whitespace
df.with_columns(
    pl.col("name").str.strip_chars()
)

# Check whether a string contains a pattern
df.filter(
    pl.col("name").str.contains("John")
)

# Replace text
df.with_columns(
    pl.col("name").str.replace("old", "new")
)
```

---

## 16. Lazy API & Query optimization

Lazy execution allows Polars to optimize the query before executing it.

```python
result = (
    pl.scan_parquet("customers.parquet")
    .filter(pl.col("income") > 3000)
    .select(["customer_id", "income", "country"])
    .group_by("country")
    .agg(
        pl.col("income").mean().alias("avg_income")
    )
    .collect()
)
```

### Inspect the query plan

```python
lf = (
    pl.scan_csv("customers.csv")
    .filter(pl.col("income") > 3000)
    .select(["customer_id", "income"])
)

print(lf.explain())
```

### Streaming execution

```python
result = (
    pl.scan_parquet("large_dataset.parquet")
    .filter(pl.col("income") > 3000)
    .group_by("country")
    .agg(pl.col("income").mean())
    .collect(engine="streaming")
)
```

Streaming can reduce memory consumption by processing data in batches, when supported by the query operations.

---

## 17. Useful expressions & shortcuts

| Expression | Description |
|---|---|
| `pl.col("x")` | Reference a column |
| `pl.lit(value)` | Create a literal value |
| `.alias("name")` | Rename an expression |
| `.cast(pl.Float64)` | Change data type |
| `.is_null()` | Check for null values |
| `.is_not_null()` | Check for non-null values |
| `.is_in([...])` | Check membership |
| `.abs()` | Absolute value |
| `.round(2)` | Round values |
| `.clip(0, 100)` | Restrict values to a range |
| `.shift(1)` | Shift values |
| `.diff()` | Calculate differences |
| `.cum_sum()` | Cumulative sum |
| `.over("group")` | Window operation |
| `.fill_null(0)` | Replace null values |

---

## 18. Best practices

1. **Prefer Lazy API** for large files and multi-step data pipelines.
2. **Prefer Parquet** over CSV for analytical workloads.
3. Use `select()` to keep only the columns you need.
4. Filter early to reduce the amount of data processed.
5. Use expressions (`pl.col`) instead of Python loops.
6. Use `with_columns()` for feature engineering.
7. Use `explain()` to understand query optimization.
8. Check data types and null values before running transformations.
9. Sort your data before applying time-series operations.
10. Use streaming when the query supports it and memory consumption is a concern.

---

## 19. Official documentation

- [Polars Documentation](https://docs.pola.rs/)
- [Python API Reference](https://docs.pola.rs/api/python/stable/reference/)
- [Lazy API Guide](https://docs.pola.rs/user-guide/lazy/using/)
- [Expressions Guide](https://docs.pola.rs/user-guide/concepts/expressions/)

---

**Goal:** Become comfortable with Polars for data transformation, ETL pipelines, feature engineering and credit risk analytics.