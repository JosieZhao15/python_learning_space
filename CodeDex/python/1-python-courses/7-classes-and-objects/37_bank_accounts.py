"""
Instance Methods
To implement a method, we need to define one inside the class. For example, if we want to create a method called .display_info(), we would define it like so:

class Student: 
  def __init__(self, name, year, enrolled, gpa):
    self.name = name
    self.year = year
    self.enrolled = enrolled
    self.gpa = gpa
  
  def display_info(self):
    print('The student ' + self.name + '\'s GPA is ' + str(self.gpa) + '!')

But remember, like a function, defining a method doesn't automatically run the code inside the method's body. We still need to call the method as follows:

mitsuha = Student('宮水三葉', 11, False, 4.0)
taki = Student('立花瀧', 11, True, 3.8)

mitsuha.display_info()
taki.display_info()

# Output:
# The student 宮水三葉's GPA is 4.0!
# The student 立花瀧's GPA is 3.8!
"""


"""
Task

Create a file called bank_accounts.py.

Let's define a BankAccount class. Then, let's use the __init__() method to set the following attributes:

first_name (string)
last_name (string)
account_id (integer)
account_type (string)
pin (integer)
balance (float)
Next, let's create three methods:

.deposit(): Add money into the account and return the new balance.
.withdraw(): Take money out by subtracting from balance and returning the withdrawn amount.
.display_balance(): Print the current value of balance.
Lastly, initialize a new object from the BankAccount class and use these methods to do the following:

Deposit $96 into the account.
Withdraw $25 from the account.
Print the current account balance.
"""


class BankAccount:

  def __init__(
    self, 
    first_name: str, 
    last_name: str, 
    account_id: int, 
    account_type: str, 
    pin: int, 
    balance: float = 0.0
    ):
    self.first_name = first_name
    self.last_name = last_name
    self.account_id = account_id
    self.account_type = account_type
    self.pin = pin
    self.balance = balance
  
  def deposit(self, amount):
    self.balance = self.balance + amount
    print(self.balance)
  
  def withdraw(self, amount):
    self.balance = self.balance - amount
    print(amount)
  
  def display_balance(self):
    print(self.balance)

my_account = BankAccount('x', 'y', 1234, 'checking', 5678, 290.5)

my_account.deposit(96)
my_account.withdraw(25)
my_account.display_balance()