# SQL Fundamentals

This folder contains beginner-friendly SQL exercises and two fictional SQLite datasets. Exercises are grouped by topic, and their answers are kept separately so you can practice before checking them.

## Folder structure

```text
SQL/
├── data/
│   ├── bookshop.sql
│   └── pet_shelter.sql
├── exercices/
│   ├── 01_fundamentals/
│   ├── 02_conditions/
│   ├── 03_strings/
│   └── 04_joins/
└── solutions/
    ├── 01_fundamentals/
    ├── 02_conditions/
    ├── 03_strings/
    └── 04_joins/
```

## Getting started

The `.sql` files in `data/` create tables and insert sample rows. They are setup scripts, not prebuilt database files. Open a new SQLite database in a SQLite client (for example, SQLiteStudio or DB Browser for SQLite), then run one setup script in that database:

- Run `data/bookshop.sql` in a database named `bookshop.db`.
- Run `data/pet_shelter.sql` in a separate database named `pet_shelter.db`.

Run each exercise in the database named at the top of its file. The setup scripts use `INSERT OR IGNORE`, so they can be run again without duplicating rows.

## SQLite vs DuckDB

Both are embedded databases: they run inside your application or local tools and do not require a separate database server. They are designed with different workloads in mind:

| | SQLite | DuckDB |
| --- | --- | --- |
| **Designed mainly for** | Storing and updating data in applications | Querying and analyzing data |
| **Storage and query approach** | Row-oriented; convenient for working with individual records | Column-oriented and vectorized; efficient for analytical queries over many rows |
| **Typical use cases** | Local application data and frequent small reads or writes | Reports, aggregations, and analysis of CSV or Parquet files |
| **Common database file extension** | `.db` or `.sqlite` | `.duckdb` |

Both support SQL and can be used for these beginner exercises. The datasets and setup scripts in this folder are currently written for SQLite; DuckDB is a natural alternative for analytical work, but the setup scripts may need small syntax changes to run there.

## SQL quick reference

SQL keywords are commonly written in uppercase for readability. SQL is declarative: describe the rows you want, and the database determines how to retrieve them.

### Basic query structure

```sql
SELECT column_a, column_b
FROM table_name
WHERE condition
ORDER BY column_a ASC
LIMIT 10;
```

`SELECT` chooses columns (use `*` for all columns), `FROM` chooses a table, and `WHERE` filters rows. `ORDER BY` sorts results (`ASC` is ascending and `DESC` is descending); `LIMIT` caps the number of returned rows.

```sql
SELECT DISTINCT city
FROM customers;
```

`DISTINCT` removes duplicate result rows.

### Aliases with `AS`

`AS` gives a column or table a temporary name in a query. The `AS` keyword can be omitted for aliases, but including it makes queries easier to read.

```sql
SELECT name AS customer_name, total AS order_total
FROM orders;
```

### Conditions

```sql
WHERE price > 20
WHERE city = 'Paris'
WHERE status <> 'cancelled'
WHERE price BETWEEN 10 AND 50
WHERE city IN ('Paris', 'Berlin')
WHERE name IS NULL
```

Comparison operators include `=`, `<>` (not equal), `<`, `<=`, `>`, and `>=`. `BETWEEN` includes both endpoints. `IN` checks against a list of values. Use `IS NULL` or `IS NOT NULL` to test for missing values; `= NULL` does not work.

Combine conditions with `AND`, `OR`, and `NOT`. Use parentheses when mixing `AND` and `OR` to make the intended order clear:

```sql
WHERE (city = 'Paris' OR city = 'Berlin')
  AND signup_date >= '2024-01-01'
```

### String matching with `LIKE`

```sql
WHERE name LIKE 'A%'     -- starts with A
WHERE name LIKE '%son%'  -- contains son
WHERE name LIKE '_at'    -- any one character, followed by at
```

In a `LIKE` pattern, `%` matches zero or more characters and `_` matches exactly one character. SQLite's default `LIKE` behavior is case-insensitive for basic English letters.

Common SQLite string expressions include `LOWER(text)`, `UPPER(text)`, `LENGTH(text)`, and `text_a || text_b` for concatenation. `AS` can name their results.

### Joins

Joins combine rows from tables using a related key. Use table aliases to keep multi-table queries readable.

```sql
SELECT c.name, o.order_date
FROM customers AS c
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id;
```

| Join | Rows returned |
| --- | --- |
| `INNER JOIN` | Only rows with a match in both tables |
| `LEFT JOIN` | Every row from the left table, plus matching rows from the right; unmatched right-side columns are `NULL` |
| `RIGHT JOIN` | Every row from the right table, plus matching rows from the left |
| `FULL OUTER JOIN` | Every row from both tables; unmatched columns are `NULL` |

`JOIN` by itself usually means `INNER JOIN`. The `ON` clause defines how rows match. If a key has duplicates, one row can match multiple rows and produce multiple output rows.

SQLite supports `RIGHT JOIN` and `FULL OUTER JOIN` starting with version 3.39.0. Use a recent SQLite version for the final join exercises.

### Query execution order

Although a query is written starting with `SELECT`, a useful simplified logical order is:

1. `FROM` and `JOIN`
2. `WHERE`
3. `SELECT`
4. `ORDER BY`
5. `LIMIT`

This is why a `SELECT` alias is not generally available inside the same query's `WHERE` clause.

## Exercises

Start with `01_fundamentals`, then continue through conditions, strings, and joins. Try writing and running each query before looking in the matching folder under `solutions/`.

## Practice tips

- Read the task carefully and list the columns and rows you expect.
- Start with `SELECT` and `FROM`, then add one clause at a time.
- Test boundary values and rows with missing data.
- For joins, check which table should preserve all of its rows before choosing the join type.
- Run the query, inspect the result, and explain why each row appears.
