# AI Bank Transaction Categorizer


## 🚀 Live Demo

**Try SpendWise AI here:**

https://spendwise-ai-raghav.streamlit.app/

The application is deployed using Streamlit Community Cloud.

## 1. Project Overview

The AI Bank Transaction Categorizer is a web application that automatically categorizes bank transactions using Generative AI.

Users can upload a CSV file containing transaction details. The application categorizes transactions, calculates monthly financial summaries, and generates AI-based spending insights.

## 2. Problem Statement

Manually categorizing bank transactions can be time-consuming. Understanding monthly spending patterns from raw transaction descriptions can also be difficult.

This project aims to simplify the process using AI and data analysis.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Model: `openai/gpt-oss-20b`

## 4. Key Features

- Upload bank transaction CSV files.
- Validate uploaded transaction data.
- Categorize transactions using Groq AI.
- Assign confidence scores to AI predictions.
- Flag low-confidence transactions for manual review.
- Calculate monthly income, spending, and savings using Pandas.
- Display monthly spending charts.
- Generate AI-based spending insights.
- Download categorized transactions as a CSV file.

## 5. AI Workflow

1. The user uploads a bank transaction CSV file.
2. Pandas validates the required columns and transaction values.
3. Sensitive account-like number sequences are masked.
4. Transaction descriptions are sent to Groq AI in batches.
5. The AI returns a category and confidence score for each transaction.
6. The application validates the AI response.
7. Transactions below the selected confidence threshold are marked as `Needs review`.
8. Pandas calculates monthly financial summaries using approved transactions.
9. Groq AI generates a plain-language spending insight from the calculated summaries.

## 6. Allowed Transaction Categories

- Food
- Rent
- Shopping
- Salary
- Transfer
- EMI
- Other

## 7. Responsible AI and Privacy

- Synthetic transaction data is used for testing.
- Account-like number sequences are masked before AI processing.
- Only the required transaction fields are sent to the AI model.
- AI responses are checked before being accepted.
- Low-confidence predictions are flagged for manual review.
- Financial totals are calculated using Pandas, not AI.
- API keys are stored in environment variables and must not be committed to GitHub.

## 8. Project Structure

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

## 9. How to Run the Project

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

## 10. Testing

Testing includes CSV validation, transaction categorization, confidence threshold handling, refund transactions, monthly calculations, and AI-generated insights.

Actual pass/fail results are recorded in `test-log.md`.

## 11. Future Improvements

- Improve categorization accuracy.
- Add more transaction categories.
- Support additional bank statement formats.
- Add more detailed financial reports.

### 12. Application Features
- AI-powered bank transaction categorization.
- Monthly income, expense, and savings summary.
- Confidence-based transaction review.
- AI-generated financial insights.
- CSV upload and download.

### 13. Test Results

The application was tested using 12 test cases covering valid CSV uploads, empty files, missing columns, invalid dates, invalid amounts, negative values, debit/credit validation, reference-only transactions, refunds, confidence threshold changes, and AI insight generation.

**Final Result: 12 Passed | 0 Failed**
