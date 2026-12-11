"""
Task

Create a new file called solar_system.py.

Next, import the following at the top of the file:

From the math module, the pi (π) variable.
From the random module, the .choice() method, renamed as ch for short.
Then, copy and paste the following list:

planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]

Next, use the ch() method to get a random string from planets and assign it to a variable called random_planet.

And use the imported pi (π) variable to calculate the surface area of a sphere:

arean = 4 * π * (r**2)
 
To do this, we'll need to know the radius r for a given random_planet (rounded to the nearest kilometer).

Write an if/elif/else statement and assign a value to r with the following in mind:

If random_planet is 'Mercury', then r is 2440.
Else, if random_planet is 'Venus', then r is 6052.
Else, if random_planet is 'Earth', then r is 6371.
Else, if random_planet is 'Mars', then r is 3390.
Else, if random_planet is 'Saturn', then r is 58232.
Else, print "Oops! An error occurred." to the console.
Lastly, calculate the area and print the name of the random_planet along with its area to the console.

Bonus: The calculated results may seem a bit long. Is there a built-in Python function that can round it?
"""


from math import pi
from random import choice as ch

planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]

random_planet = ch(planets)
print(f'Randomly selected planet: \n{random_planet}')

def area():
  if random_planet == 'Mercury':
    r = 2440
    print(f'\n{random_planet}\'s radius: \n{r}')
    area = int(4 * pi * (r ** 2))
    print(f'\n{random_planet}\'s surface area: \n{area}')
  elif random_planet == 'Venus':
    r = 6052
    print(f'\n{random_planet}\'s radius: \n{r}')
    area = int(4 * pi * (r ** 2))
    print(f'\n{random_planet}\'s surface area: \n{area}')
  elif random_planet == 'Earth':
    r = 6371
    print(f'\n{random_planet}\'s radius: \n{r}')
    area = int(4 * pi * (r ** 2))
    print(f'\n{random_planet}\'s surface area: \n{area}')
  elif random_planet == 'Mars':
    r = 3390
    print(f'\n{random_planet}\'s radius: \n{r}')
    area = int(4 * pi * (r ** 2))
    print(f'\n{random_planet}\'s surface area: \n{area}')
  elif random_planet == 'Saturn':
    r = 58232
    print(f'\n{random_planet}\'s radius: \n{r}')
    area = int(4 * pi * (r ** 2))
    print(f'\n{random_planet}\'s surface area: \n{area}')
  else:
    print('Oops! An error occurred.')


area()