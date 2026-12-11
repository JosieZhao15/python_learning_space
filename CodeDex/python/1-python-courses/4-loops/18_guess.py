"""
A while loop looks very similar to an if statement.
Just like an if statement, it executes the code if the condition is True.

However, the difference is that the while loop will continue to execute the code inside of it,
over and over again, as long as the condition is True.
"""

guess = 0
tries = 0

while guess != 6 and tries < 3:
  guess = int(input('Guess number: '))
  tries = tries + 1

if guess != 6:
  print('You ran out of tries!')
else:
  print('You got it!')
