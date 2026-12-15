"""
Linear Search:
    Linear search goes through each item in the list one by one from the beginning, checking if it's the value we're looking for.
    If it finds the value, it returns True.
    If it gets to the end without finding it, it returns False.

Linear Search Code Solutions:
    - a for loop
    - if statement
    
    # code example:
    def linear_search(input_list, target_value): 

    for item in input_list: 
        if item == target_value: 
        return True 

    return False

    balls = ['🏀', '⚾️', '🎾', '⚽️', '🏐', '🏈']

    print(linear_search(balls, '🏈')) # True
    print(linear_search(balls, '🥎')) # False

Efficiency
    In the best case, the email we’re looking for is the first item in the list. Our algorithm checks one value and immediately returns True. Super fast!
    In the worst case, the email isn’t in the list at all. Our algorithm has to check every single value before returning False. There’s no way to know for sure without checking them all!
"""

"""
Task Instructions
Let's write a linear search in Python!

We've provided you the skeleton for a function named linear_search() that takes an input_list and target_value as input.

def linear_search(input_list, target_value):
  # some code

Return True if the list contains the target value and False otherwise.

At the bottom of the code, we're testing your function with different values.

email_list = [
  'dwight.schrute@dundermifflin.com', 
  'michael.scott@dundermifflin.com',
  'mgoodyear@lumonindustries.com',
  'walter.white@jpwynnehigh.edu',
  'hank@dea.gov',
  'kimberly.finkle@essexu.edu',
  'sheldon@caltech.edu',
  'elliot@allsafe.com',
  'mr.robot@fsociety.com',
  'mulder@fbi.gov',
  'carrie@sexandthecity.tvs',
  'pleasecallmebarney@yahoo.com',
  'buffy@sunnydale.edu'
]

print(linear_search(email_list, 'mgoodyear@lumonindustries.com'))
print(linear_search(email_list, 'mark.scout@lumonindustries.com'))

Feel free to add your own tests.
"""

def linear_search(email_list, target_email):
  for repetition in range(len(email_list)):
    if email_list[repetition] == target_email:
      return email_list[repetition], target_email, True
  return email_list[repetition], target_email, False

email_list = [
  'dwight.schrute@dundermifflin.com', 
  'michael.scott@dundermifflin.com',
  'mgoodyear@lumonindustries.com',
  'walter.white@jpwynnehigh.edu',
  'hank@dea.gov',
  'kimberly.finkle@essexu.edu',
  'sheldon@caltech.edu',
  'elliot@allsafe.com',
  'mr.robot@fsociety.com',
  'mulder@fbi.gov',
  'carrie@sexandthecity.tvs',
  'pleasecallmebarney@yahoo.com',
  'buffy@sunnydale.edu'
]

print(linear_search(email_list, 'mgoodyear@lumonindustries.com'))
print(linear_search(email_list, 'mark.scout@lumonindustries.com'))