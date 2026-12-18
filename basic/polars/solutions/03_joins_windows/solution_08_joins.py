import polars as pl

customers = pl.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "country": ["BE", "FR", "BE", "NL", "FR"],
    "income": [2800, 4500, 3200, 2500, 6200],
})
loans = pl.DataFrame({
    "loan_id": [1, 2, 3, 4, 5, 6],
    "customer_id": [101, 101, 102, 103, 105, 106],
    "loan_amount": [5000, 2000, 10000, 7000, 15000, 3000],
})

inner_join = customers.join(loans, on="customer_id", how="inner")
left_join = customers.join(loans, on="customer_id", how="left")
orphan_loans = loans.join(
    customers.select("customer_id"), on="customer_id", how="anti"
)
loan_totals_by_customer = loans.group_by("customer_id").agg(
    pl.col("loan_amount").sum().alias("total_loan_amount")
)
average_loan_by_country = (
    customers.join(loans, on="customer_id", how="inner")
    .group_by("country")
    .agg(pl.col("loan_amount").mean().alias("average_loan_amount"))
)
customers_without_loans = customers.join(
    loans.select("customer_id").unique(),
    on="customer_id",
    how="anti",
)

print("Inner join:\n", inner_join)
print("Left join:\n", left_join)
print("Loans for unknown customers:\n", orphan_loans)
print("Loan totals per customer:\n", loan_totals_by_customer)
print("Average loan amount per country:\n", average_loan_by_country)
print("Customers without loans:\n", customers_without_loans)