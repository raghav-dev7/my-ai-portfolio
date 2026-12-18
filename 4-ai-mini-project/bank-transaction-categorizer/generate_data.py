import csv
import random
from datetime import datetime, timedelta

transactions = [
    ("Salary credited", 0, 45000),
    ("Swiggy food order", 350, 0),
    ("Zomato restaurant", 520, 0),
    ("Amazon shopping", 1800, 0),
    ("Monthly house rent", 12000, 0),
    ("Electricity bill", 1200, 0),
    ("Mobile recharge", 299, 0),
    ("Uber ride", 250, 0),
    ("EMI payment", 5000, 0),
    ("Grocery purchase", 1500, 0),
    ("Movie tickets", 600, 0),
    ("Money transfer received", 0, 2000),
    ("Refund received", 0, 750),
    ("ATM withdrawal", 2000, 0),
    ("Internet bill", 799, 0),
]

rows = []
balance = 10000
start_date = datetime(2026, 1, 1)

for i in range(120):
    narration, debit, credit = random.choice(transactions)

    if debit == 0:
        amount = credit + random.randint(-100, 100)
        amount = max(1, amount)
        debit = 0
        credit = amount
    else:
        amount = debit + random.randint(-100, 100)
        amount = max(1, amount)
        debit = amount
        credit = 0

    balance = balance - debit + credit

    date = start_date + timedelta(days=i)

    rows.append([
        date.strftime("%Y-%m-%d"),
        narration,
        debit,
        credit,
        balance
    ])

with open("data/bank_transactions.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "txn_date",
        "narration",
        "debit",
        "credit",
        "balance"
    ])

    writer.writerows(rows)

print("Successfully generated 120 transactions!")
print("File saved: data/bank_transactions.csv")