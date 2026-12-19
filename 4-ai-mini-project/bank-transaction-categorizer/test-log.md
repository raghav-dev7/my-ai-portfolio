# Test Log – AI Bank Transaction Categorizer

## Testing Environment

- Language: Python
- Framework: Streamlit
- Data processing: Pandas
- AI provider: Groq API
- Model: openai/gpt-oss-20b
- Dataset: Synthetic bank transactions

## Test Cases

| ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Upload valid CSV | CSV uploads and displays correctly | Valid CSV uploaded successfully without errors | Pass |
| TC02 | Upload empty CSV | Clear empty-file error | Displayed "The uploaded CSV file is empty." | Pass |
| TC03 | Upload CSV with missing column | Missing-column error | Missing required columns error displayed.| Pass |
| TC04 | Upload invalid transaction date | Date validation error | Displayed "Invalid transaction date found." | Pass |
| TC05 | Enter non-numeric debit value | Numeric validation error | Displayed "Invalid numeric value in debit column." | Pass |
| TC06 | Enter negative transaction amount | Validation error | Displayed "Negative transaction amounts are invalid." | Pass |
| TC07 | Both debit and credit have values | Transaction validation error | Displayed "Each transaction must have either debit or credit, not both." | Pass |
| TC08 | Neither debit nor credit has a value | Transaction validation error | Rejected transaction with both debit and credit blank. | Pass |
| TC09 | Transaction has reference-only narration | AI returns a valid category or flags for review | Reference-only narration was flagged for manual review; categorization completed successfully. | Pass |
| TC10 | Upload a refund recorded as credit | Credit is included in monthly inflows | Refund transaction was categorized as Other, approved, and included in the monthly credit calculations. | Pass |
| TC11 | Increase confidence threshold | More uncertain transactions move to review | Verified by user | Pass |
| TC12 | Generate monthly AI insight | Spending insight is displayed | Verified by user | Pass |

## Summary

- Total test cases: 12
- Passed: 12
- Failed: 0
- Pending: 0

## Observations

All 12 test cases were executed and recorded.

The application successfully handled valid and invalid CSV files, transaction validation, reference-only narrations, refund transactions, confidence threshold adjustments, and AI-generated monthly insights.

The test results indicate that the tested application workflows behaved as expected. Further testing with manually labelled transactions would help evaluate categorization accuracy more reliably.

## Prompt Improvement and Retesting

### Initial Prompt
The initial prompt provided general transaction categorization instructions.

### Problem Identified
The first improved prompt returned a JSON object with the top-level key `transactions`, while the Python application expected `categories`.

This caused the error:

`Invalid AI JSON structure.`

### Improvement Made
The prompt was corrected to:
- Use the exact JSON key `categories`.
- Provide clearer rules for refunds and unclear descriptions.
- Assign low confidence to reference-only narrations.
- Require one result for every transaction index.
- Restrict categories to the seven allowed options.

### Retest Results

| Metric | Retest Result |
|---|---|
| Dataset size | 120 transactions |
| Categorization | Completed successfully |
| Approved | 99 |
| Needs review | 21 |
| Refund category | Other |
| Refund status | Approved |

### Conclusion
The first prompt revision exposed a JSON structure mismatch. Correcting the output format resolved the error. The revised prompt completed categorization successfully and handled the refund transaction.

The number of approved transactions changed between runs, so this alone does not prove improved classification accuracy. A manually labelled dataset is needed to measure accuracy properly.
