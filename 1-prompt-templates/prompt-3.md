# Prompt 3 – Monthly Financial Calculations

## Objective
Calculate monthly income, spending and savings from categorized bank transactions.

### 1. Original Weak Prompt

Calculate the monthly income and expenses from bank transactions.

### 2. Improved Prompt

You are a Python Pandas data analysis assistant.

Write Python code to calculate monthly financial summaries from a bank transaction DataFrame.

Requirements:

1. Use Pandas for all financial calculations.
2. Group transactions by month using the transaction date.
3. Calculate total income using the credit column.
4. Calculate total spending using the debit column.
5. Calculate savings using income minus spending.
6. Exclude transactions marked Needs review.
7. Include the month, income, spending and savings in the final DataFrame.
8. Handle cases where no approved transactions are available.
9. Do not use an AI model to calculate financial totals.

### 3. Result and Measurement

### 3. Result and Measurement

- Library: Pandas
- Monthly income calculation: Implemented and tested.
- Monthly spending calculation: Implemented and tested.
- Monthly savings calculation: Implemented and tested.
- Low-confidence transactions: Excluded from automatic financial totals.
- Application testing: Monthly financial summaries displayed successfully.
- Test coverage: Included in the 12 recorded application test cases.
- Result: Financial summaries are calculated using Pandas rather than the AI model.

### 4. Learning

Pandas provides accurate and repeatable financial calculations. AI should explain financial patterns rather than calculate the actual totals.
