# AI-Generated Summary – Bank Transaction Categorizer

## Topic
AI-Based Bank Transaction Categorization

## Summary

The Bank Transaction Categorizer is a Python-based application that uses Generative AI to classify bank transactions into predefined financial categories.

Users can upload bank statement CSV files containing transaction dates, descriptions, debit amounts, credit amounts and balances.

The application validates the uploaded data using Pandas and sends masked transaction descriptions to the Groq API for AI categorization.

Each transaction receives a category and confidence score. Transactions below the selected confidence threshold are marked for manual review.

Pandas calculates monthly income, spending and savings using approved transactions. The application also provides charts, downloadable categorized transaction data and AI-generated monthly spending insights.

## Key Technologies

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI

## What I Verified

1. Checked that the application supports CSV uploads.
2. Verified that transactions are categorized using AI.
3. Checked that monthly financial calculations use Pandas.
4. Verified that low-confidence transactions move to manual review.
5. Tested AI-generated monthly spending insights.

## Learning

AI can help automate repetitive tasks and explain data, while traditional programming libraries such as Pandas are useful for reliable calculations and validation.
