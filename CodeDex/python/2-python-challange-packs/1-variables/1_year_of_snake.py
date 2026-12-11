"""
Task Instructions

Instructions
The next Year of the Snake is in 2037. But since you're learning Python, this is your year! 🧧

Snakes shed, adapt, and transform. And so can you.

Create 4 variables, each with a different data type:

year → an integer for the current year
focus → a float for your energy level (0.0-1.0)
skin → a string for something holding you back
shedding → a boolean; are you ready to let go?
Then, print each variable.
"""

year = int(2026)
print(year)

focus = float(3.5)
print(focus)

skin = str('sadness')
print(skin)

shedding = year >= 2026 and (skin == 'sadness' and (not focus < 1))
print(shedding)