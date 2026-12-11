"""
User Input
Thus far, we've only been outputting things to the user, making our programs one-sided and not that fun. Almost every popular website, mobile app, or video game nowadays has both input and output.

So how do we get input from the user?

Python uses the input() function to get user input:

username = input('Enter your name: ')

print(username)

"""


score = 0           # score is 0
score = 4 + 3       # score is now 7
score = 4 - 3       # score is now 1
score = 4 * 3       # score is now 12
score = 4 / 3       # score is now 1.3333

#print(score)        # Output: 1.3333

pizza = 2.99
coke = 0.99

total = pizza + coke

tip = total * 0.2

#print(tip) # Output: 0.796

tip = (pizza + coke) * 0.2
#print(tip)

fahrenheit = 50
celsius = (fahrenheit - 32) / 1.8
print(celsius)