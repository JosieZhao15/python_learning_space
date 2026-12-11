"""
Task Instructions
You just got your first credit card! 😅

Each month, the bank adds interest to any unpaid balance. That means your debt can quietly grow...

Let's see how much you’ll owe next month:

balance=balance+(balance×interest rate)
Create two variables:

balance for how much you owe (e.g. 250.00).
rate for the interest rate (e.g. 0.02 for 2%).
Calculate how much you owe with interest.

Print the new balance.
"""

balance = float(250)
print(balance)

rate = float(0.02)
print(rate)

balance = balance + (balance * rate)
print(balance)