import polars as pl

loans = pl.DataFrame({
    "loan_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "customer_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "loan_amount": [5000, 12000, 8000, 15000, 3000, 20000, 7000, 11000],
    "interest_rate": [0.05, 0.07, 0.06, 0.09, 0.04, 0.08, 0.05, 0.07],
    "credit_score": [720, 650, 710, 580, 790, 620, 740, 680],
    "default": [0, 0, 0, 1, 0, 1, 0, 0],
})

portfolio_metrics = loans.select(
    pl.col("loan_amount").sum().alias("total_outstanding_loan_amount"),
    pl.col("interest_rate").mean().alias("average_interest_rate"),
    pl.col("default").mean().alias("default_rate"),
)

segmented_loans = loans.with_columns(
    pl.when(pl.col("credit_score") < 650)
    .then(pl.lit("Low"))
    .when(pl.col("credit_score") < 720)
    .then(pl.lit("Medium"))
    .otherwise(pl.lit("High"))
    .alias("credit_score_segment")
)
default_rate_by_segment = segmented_loans.group_by(
    "credit_score_segment"
).agg(pl.col("default").mean().alias("default_rate"))
loan_amount_exposed_to_default = loans.filter(pl.col("default") == 1).select(
    pl.col("loan_amount").sum().alias("loan_amount_exposed_to_default")
)
highest_default_rate_segment = (
    default_rate_by_segment.sort(
        ["default_rate", "credit_score_segment"],
        descending=[True, False],
    )
    .head(1)
)
segment_summary = segmented_loans.group_by("credit_score_segment").agg(
    pl.len().alias("number_of_loans"),
    pl.col("loan_amount").sum().alias("total_loan_amount"),
    pl.col("interest_rate").mean().alias("average_interest_rate"),
    pl.col("default").mean().alias("default_rate"),
)

print("Portfolio metrics:\n", portfolio_metrics)
print("Default rate by segment:\n", default_rate_by_segment)
print("Loan amount exposed to default:\n", loan_amount_exposed_to_default)
print("Segment with highest default rate:\n", highest_default_rate_segment)
print("Segment summary:\n", segment_summary)