# Bug Fix – Excluding Transactions Needing Review

## 1. Solution

The monthly financial calculation function was designed to filter the DataFrame before calculating financial totals.

## 2. Code Fix

```python
approved = df[
    df["status"] == "Approved"
].copy()
```

Only approved transactions are included in the monthly calculations.

## 3. Calculations

```python
monthly = (
    approved.groupby("month")
    .agg(
        income=("credit", "sum"),
        spending=("debit", "sum")
    )
    .reset_index()
)

monthly["savings"] = (
    monthly["income"] - monthly["spending"]
)
```

## 4. Verification

The application was tested by increasing the confidence threshold.

Transactions with confidence scores below the threshold moved to "Needs review".

The calculation function uses only approved transactions, preventing those transactions from contributing to automatic financial totals.

## 5. Learning

Filtering uncertain AI results before financial calculations improves reliability and demonstrates why AI output should be validated before being used.
