import pandas as pd


def calculate_monthly_finances(df):

    # Include only approved transactions
    approved = df[
        df["status"] == "Approved"
    ].copy()

    if approved.empty:
        return pd.DataFrame(
            columns=["month", "income", "spending", "savings"]
        )

    # Extract month from transaction date
    approved["month"] = (
        approved["txn_date"]
        .dt.to_period("M")
        .astype(str)
    )

    # Calculate income and spending
    monthly = (
        approved.groupby("month")
        .agg(
            income=("credit", "sum"),
            spending=("debit", "sum")
        )
        .reset_index()
    )

    # Calculate savings
    monthly["savings"] = (
        monthly["income"] - monthly["spending"]
    )

    return monthly