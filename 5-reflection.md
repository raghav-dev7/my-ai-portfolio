# Project Reflection – SpendWise AI

## 1. What AI Did Well

AI helped me understand how to build a bank transaction categorization application using Python, Streamlit, Pandas, and the Groq API. It helped generate transaction categories, create financial insights, and improve the application's workflow.

## 2. What AI Did Not Do Well

Sometimes the AI returned an incorrect JSON structure or categorized uncertain transactions incorrectly. This showed me that AI-generated responses cannot always be trusted without validation.

## 3. What I Learned

- How to integrate a Large Language Model API into a Python application.
- How to use prompt engineering to guide AI responses.
- How to validate AI-generated JSON responses.
- How to process CSV files using Pandas.
- How to build interactive applications using Streamlit.
- How to manage API keys securely using environment variables and Streamlit Secrets.
- Why low-confidence AI predictions should be reviewed by users.

## 4. Improvements I Made

I improved the categorization prompt to require a consistent JSON structure. Initially, the AI returned a different top-level JSON key than the application expected. I corrected the prompt and successfully retested the application.

I also added input validation, sensitive information masking, confidence-based review, and error handling.

I tested the application with 12 test cases, and all 12 passed. The tests covered valid and invalid CSV files, transaction amounts, refunds, confidence thresholds, and AI-generated insights.

The prompt correction resolved the JSON structure mismatch. However, I have not yet measured overall categorization accuracy against manually labelled data.

## 5. Future Improvements

- Improve categorization accuracy for unusual transaction descriptions.
- Support more transaction formats.
- Add user authentication and personalized financial reports.
- Provide more detailed spending analysis.

## 6. Conclusion

Building SpendWise AI helped me understand how Generative AI can be integrated into a practical application. I learned that AI should assist decision-making rather than replace validation and human review.