# Prompt 1 – Bank Transaction Categorization

## Objective
Use Generative AI to categorize bank transactions into predefined financial categories.

### 1. Original Weak Prompt

Categorize these bank transactions into suitable categories.

### 2. Improved Prompt

You are an expert bank transaction categorization assistant.

Analyze the supplied transaction descriptions and categorize each transaction using only these categories:

- Food
- Rent
- Shopping
- Salary
- Transfer
- EMI
- Other

Return the result as valid JSON using this structure:

{
  "categories": [
    {
      "txn_index": 0,
      "category": "Food",
      "confidence": 0.95
    }
  ]
}

Rules:
1. Do not create additional categories.
2. Preserve the original transaction index.
3. Assign a confidence score between 0 and 1.
4. Do not include explanations outside the JSON.
5. If the narration is unclear, use Other and provide an appropriately lower confidence score.
6. Categorize every supplied transaction exactly once.

### 3. Result and Measurement

- Test dataset: 120 transactions.
- Retest result: 99 approved and 21 marked as Needs review.
- JSON response validation: Successfully completed after correcting the top-level key to `categories`.
- Classification accuracy: Not yet measured against manually labelled ground-truth data.

### 4. Learning

Providing clear category restrictions and a fixed JSON structure makes AI output easier to validate and process using Python.
