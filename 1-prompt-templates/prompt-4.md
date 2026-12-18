# Prompt 4 – Confidence Scoring and Manual Review

## Objective
Identify uncertain AI transaction classifications and send them for manual review.

### 1. Original Weak Prompt

Check whether the AI is confident about its transaction categories.

### 2. Improved Prompt

You are an AI transaction classification assistant.

For every transaction, return:
- Transaction index
- Predicted category
- Confidence score between 0 and 1

Follow these rules:

1. Use only the seven predefined categories: Food, Rent, Shopping, Salary, Transfer, EMI and Other.
2. Assign a confidence score between 0 and 1.
3. Do not invent transaction details.
4. Return every transaction exactly once.
5. Follow the required JSON output format.

The Python application will compare each confidence score against a user-defined threshold.

Transactions meeting or exceeding the threshold should be marked Approved.

Transactions below the threshold should be marked Needs review.

### 3. Result and Measurement

- Confidence threshold: Adjustable through Streamlit.
- Default threshold: 0.70.
- Approved transactions: Displayed separately.
- Needs review transactions: Highlighted in amber.
- Testing: Increasing the threshold successfully moved additional transactions into Needs review.

### 4. Learning

Confidence-based review helps prevent uncertain AI classifications from automatically affecting financial summaries.
