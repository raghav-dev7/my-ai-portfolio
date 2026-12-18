# Prompt 2 – CSV Validation and Error Handling

## Objective
Validate uploaded bank transaction CSV files and prevent incorrect data from entering the application.

### 1. Original Weak Prompt

Check whether the uploaded CSV file is correct.

### 2. Improved Prompt

You are a Python data validation assistant.

Write Python code using Pandas to validate an uploaded bank transaction CSV file.

The CSV must contain these columns:

- txn_date
- narration
- debit
- credit
- balance

Validation requirements:

1. Check whether the CSV is empty.
2. Check whether all required columns exist.
3. Validate transaction dates.
4. Validate numeric values in debit, credit and balance.
5. Allow blank debit or credit values.
6. Reject negative transaction amounts.
7. Ensure each transaction contains either a debit or credit, but not both.
8. Display clear and understandable error messages.
9. Return a cleaned DataFrame if validation succeeds.

Use appropriate exception handling and avoid silently accepting invalid data.

### 3. Result and Measurement

- Library: Pandas
- Application: Streamlit
- Validation implemented: Required columns, dates, numeric values and transaction amounts.
- Initial testing: Valid CSV upload and validation worked successfully.
- Additional edge-case testing: Pending.

### 4. Learning

Detailed validation instructions help generate more reliable code and prevent invalid financial data from affecting calculations.
