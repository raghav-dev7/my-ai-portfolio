# Bug Found – Monthly Financial Calculations

## 1. Problem

While developing the Bank Transaction Categorizer, an important issue to consider was whether transactions marked "Needs review" could accidentally be included in monthly financial calculations.

## 2. Why This Is a Problem

Low-confidence AI classifications are uncertain. Including them in automatic financial totals could produce misleading income and spending summaries.

## 3. How the Issue Was Identified

The monthly calculation logic was reviewed to verify whether it filtered transactions based on their approval status before calculating totals.

## 4. Expected Behaviour

Only transactions marked "Approved" should contribute to monthly income, spending and savings calculations.

## 5. Verification

The application was tested with different confidence thresholds. Transactions moved to "Needs review" when the threshold increased.

The monthly calculation function filters approved transactions before calculating totals.
