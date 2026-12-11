"""
Classes:
Classes serve as a template for the objects created using that class.
Simply put, a class is like a blueprint. It can make a bunch of objects with identical sets of attributes,
similar to how a car manufacturer can use a model blueprint to build hundreds of cars with different colors,
interiors, wheels, etc.

Here's the basic syntax for creating a class in Python:

class Name:
  # Attributes inside
"""


"""
Task

Suppose we're building a food delivery app and want to store restaurants' info. 🍽️

Create a Restaurant class in a restaurants.py file with the following attributes:

.name of the type str
.category of the type str
.rating of the type float
.delivery of the type bool
Make these empty/default values for now.

Nothing should happen when you run the code, because we have yet to use this class. In the next exercise, we will start using it!
"""

class Restaurant:
  name = ''
  category = ''
  rating = 0.0
  delivery = True