# AI Bank Transaction Categorizer – SpendWise AI

## 🚀 Live Demo

**Try SpendWise AI here:**

[SpendWise AI – Live Application](https://spendwise-ai-raghav.streamlit.app/)

The application is deployed using Streamlit Community Cloud.

---

## 1. Project Overview

SpendWise AI is an AI-powered Bank Transaction Categorizer built using Python, Streamlit, Pandas, and the Groq API.

Users can upload a bank-statement-style CSV file. The application automatically categorizes transactions, calculates monthly financial summaries, and generates AI-powered spending insights.

The application also identifies low-confidence predictions and flags them for manual review.

## 2. Problem Statement

Manually categorizing bank transactions can be time-consuming, especially when bank statements contain raw descriptions such as UPI references, merchant names, and transaction identifiers.

Understanding monthly spending patterns from these descriptions can also be difficult.

This project aims to simplify transaction categorization and monthly spending analysis using Generative AI and data processing.

## 3. Dataset Source

The project uses a synthetic bank transaction dataset generated for testing and demonstration purposes.

The sample CSV file is stored in the `data/` directory.

The dataset contains the following columns:

| Column | Description |
|---|---|
| `txn_date` | Transaction date |
| `narration` | Raw transaction description |
| `debit` | Debit amount |
| `credit` | Credit amount |
| `balance` | Running account balance |

The dataset contains more than 100 transaction records.

No real personal or confidential banking information is used.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Groq model: `openai/gpt-oss-20b`

## 5. Key Features

- Upload bank transaction CSV files.
- Preview uploaded transaction data.
- Validate required columns and transaction values.
- Categorize transactions using Groq AI.
- Process transactions in batches.
- Assign confidence scores to AI predictions.
- Flag low-confidence transactions for manual review.
- Calculate monthly income, spending, and savings using Pandas.
- Display monthly spending charts.
- Generate AI-based monthly spending insights.
- Download categorized transactions as a CSV file.
- Adjust the confidence threshold.

## 6. AI Workflow

1. The user uploads a bank transaction CSV file.
2. Pandas validates the required columns and transaction values.
3. Account-like number sequences are masked before AI processing.
4. Required transaction information is sent to Groq AI in batches.
5. The AI categorizes each transaction into one of the predefined categories.
6. The AI returns structured JSON containing the transaction index, category, and confidence score.
7. The application validates the AI response and checks for missing or invalid results.
8. Transactions below the selected confidence threshold are marked as `Needs review`.
9. Only approved transactions are included in automatic financial calculations.
10. Pandas calculates monthly income, spending, savings, and category totals.
11. Groq AI generates a plain-language monthly spending insight using the calculated financial summaries.

## 7. Allowed Transaction Categories

The application uses seven predefined categories:

- Food
- Rent
- Shopping
- Salary
- Transfer
- EMI
- Other

## 8. Prompts Used

The project uses two separate prompt files.

**Categorization Prompt**

File: `prompts/categorization_prompt.txt`

This prompt instructs the Groq model to categorize transaction descriptions into the predefined categories and return valid JSON containing:

- `txn_index`
- `category`
- `confidence`

**Monthly Insights Prompt**

File: `prompts/insights_prompt.txt`

This prompt instructs the AI to analyze calculated monthly financial information and generate a simple spending summary with observations and suggestions.

## 9. Confidence-Based Review System

The application uses a configurable confidence threshold.

- Transactions meeting the selected threshold are marked as approved.
- Transactions below the threshold are marked as `Needs review`.
- The number of transactions held for review is displayed.
- Transactions requiring review are excluded from automatic financial totals.

This helps reduce the risk of incorrect AI predictions affecting monthly summaries.

## 10. Monthly Financial Calculations

All financial calculations are performed using Pandas.

The application calculates:

- Monthly income
- Monthly spending
- Monthly savings
- Category-wise spending totals

The Groq model is not used to calculate financial totals. It only generates a natural-language explanation based on the calculated results.

## 11. Prompt Improvement and Retesting

During testing, an issue was identified with the expected JSON response structure.

The categorization prompt was updated to specify the correct top-level JSON key, `categories`, along with the required transaction fields.

After making this prompt change, the application was tested again using a 120-row refund test dataset.

**Retest Results:**

- Total transactions: 120
- Approved transactions: 99
- Transactions requiring review: 21
- Refund transaction: Successfully processed and approved.

The updated prompt resolved the JSON output structure mismatch during the retest. The result demonstrates improved compatibility with the application's response validation.

However, this test does not establish that overall categorization accuracy improved.

## 12. Testing

The application was tested using 12 test cases covering normal inputs, invalid files, transaction validation, AI categorization, and monthly insights.

| Test ID | Test Scenario | Result |
|---|---|---|
| TC01 | Valid CSV upload | Pass |
| TC02 | Empty CSV | Pass |
| TC03 | Missing required columns | Pass |
| TC04 | Invalid transaction date | Pass |
| TC05 | Non-numeric debit amount | Pass |
| TC06 | Negative transaction amount | Pass |
| TC07 | Both debit and credit present | Pass |
| TC08 | Neither debit nor credit present | Pass |
| TC09 | Reference-only narration | Pass |
| TC10 | Refund transaction as credit | Pass |
| TC11 | Confidence threshold change | Pass |
| TC12 | AI monthly insight generation | Pass |

**Final Test Summary:**

- Total test cases: 12
- Passed: 12
- Failed: 0
- Pending: 0

Detailed test observations are available in `test-log.md`.

## 13. Responsible AI and Privacy

The project follows basic responsible AI and data privacy practices:

- Synthetic transaction data is used for testing.
- Real personal or confidential banking information must not be uploaded.
- Account-like number sequences are masked before AI processing.
- Only the required transaction fields are sent to the AI model.
- AI responses are validated before being accepted.
- Low-confidence predictions are flagged for manual review.
- Financial calculations are performed using Pandas rather than AI.
- API keys are stored in environment variables or Streamlit Secrets.
- API keys and confidential credentials are never committed to GitHub.

## 14. Project Structure

```text
bank-transaction-categorizer/
├── app.py
├── generate_data.py
├── requirements.txt
├── .env.example
├── README.md
├── test-log.md
├── data/
│   └── bank_transactions.csv
└── prompts/
    ├── categorization_prompt.txt
    └── insights_prompt.txt
```

## 15. How to Run the Project Locally

**Step 1: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 2: Create a `.env` file**

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Never upload the actual `.env` file to GitHub.

**Step 3: Run the application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 16. Deployment

The application is deployed using Streamlit Community Cloud.

The Groq API key is configured through Streamlit Secrets rather than being hardcoded in the source code.

**Live Application:**

[https://spendwise-ai-raghav.streamlit.app/](https://spendwise-ai-raghav.streamlit.app/)

## 17. Future Improvements

- Improve transaction categorization accuracy.
- Support additional bank statement formats.
- Add customizable transaction categories.
- Provide more detailed financial reports.
- Introduce historical spending comparisons.
- Improve transaction review and correction features.

## 18. Conclusion

SpendWise AI demonstrates how Generative AI can be combined with traditional data processing to simplify bank transaction categorization and monthly spending analysis.

The project uses Groq AI for transaction classification and natural-language insights, while Pandas handles validation and financial calculations.

It also demonstrates confidence-based review, structured AI responses, prompt improvement, testing, and responsible AI practices.