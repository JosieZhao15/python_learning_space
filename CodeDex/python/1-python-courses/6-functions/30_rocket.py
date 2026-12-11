"""
Suppose you're a NASA intern, and your team is calculating the distance a rocket needs to travel. The value calculated is in kilometers, while the next step requires miles. Your manager quickly writes this on the board:

miles = kilometer/1.609

Create a new file called rocket.py.
Define a function named distance_to_miles() that converts a distance from kilometers to miles. It should:

Take in one parameter named distance (the distance in kilometers).
Print the distance in miles.
After, call the function and use 10000 as the argument.
"""

def distance_to_miles(distance_in_kilometer):
  distance_in_miles = distance_in_kilometer / 1.609
  print(f'Distance in miles: {distance_in_miles}')

distance_to_miles(10000)