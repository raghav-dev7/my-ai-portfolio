# Prompt 5 – AI Monthly Spending Insights

## Objective
Generate understandable financial insights using monthly summaries calculated by Pandas.

### 1. Original Weak Prompt

Analyze my spending and give me suggestions to save money.

### 2. Improved Prompt

You are a personal finance assistant.

Analyze the supplied monthly financial summary and explain the spending patterns in simple language.

Requirements:

1. Identify the largest spending category.
2. Mention notable spending patterns.
3. Explain whether the month has positive or negative savings.
4. Suggest two practical ways to manage spending.
5. Use only the supplied figures.
6. Do not invent amounts, transactions or categories.
7. Do not recalculate financial totals.
8. If there is insufficient information, say so clearly.
9. Keep the response concise and easy to understand.

The financial figures have already been calculated using Pandas. Your task is to explain them, not calculate them.

### 3. Result and Measurement

- AI provider: Groq API.
- Model: openai/gpt-oss-20b.
- Monthly financial summary: Successfully analyzed.
- Largest spending category: Identified.
- Spending patterns: Explained.
- Savings status: Explained.
- Practical suggestions: Generated.
- Application testing: AI monthly insight generated successfully.

### 4. Learning

Providing calculated financial figures instead of raw transaction data helps limit unnecessary data sharing and keeps financial calculations separate from AI-generated explanations.
