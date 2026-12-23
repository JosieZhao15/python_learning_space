class BankAccount:

    def __init__(self, initial_balance = 0):
        self.balance = initial_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Deposit must be higher than 0')
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Withdraw must be higher than 0')
        if amount > self.balance:
            raise ValueError('Insufficient funds')
        self.balance -= amount
        return self.balance

account = BankAccount()
first_deposit = account.deposit(100)
print(f'First Deposit Amount: ${first_deposit}')

