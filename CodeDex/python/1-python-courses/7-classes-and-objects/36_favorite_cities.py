"""
The __init__() Method:
Using __init__() in our class definition lets us construct objects with unique attributes.
When we create a new Student() object, we can pass in values for each attribute to initialize the new object,
all in a single line!
"""

"""
Task

Ever wonder how many people live in New York City? What about London?

Create a favorite_cities.py program.

Let's make a City class that uses the __init__() method to define the following attributes:

name (string)
country (string)
population (integer rounded to the nearest thousand people)
landmarks (list of strings)
Next, create an object for your hometown and assign the attributes above.

Lastly, create another object for the city that you've always wanted to visit!

Bonus: Add 2-3 more attributes, like nickname, founding year, mayor, etc.
"""

class City:
  def __init__(self, name, country, population, landmarks):
    self.name = name
    self.country = country
    self.population = population
    self.landmarks = landmarks

san_francisco = City('San Francisco', 'US', 800000, ['Golden Gate Bridge', 'Salesforce Tower'])

print(vars(san_francisco))