"""
Decorator:
    A decorator in Python is a function that takes another function,
    adds some extra behavior to it, and returns the modified function.
    for example, You have an existing function. Instead of changing its
    original code, you wrap it with another function to give it additional capabilities.
"""

# Decorator Syntax:
def my_decorator(function):
    def wrapper():

        function()

    return wrapper


# Decorator Code Example:
def my_decorator(func):
    def wrapper():
        print("Before the function runs")
        func()
        print("After the function runs")
    return wrapper

# Apply the decorator - Approach 1:
def say_hello():
    print("Hello!")

say_hello = my_decorator(say_hello)
say_hello() # call the function

# Apply the decorator - Approach 2:
@my_decorator
def say_hello():
    print("Hello!")
say_hello()




"""
Generators:
    Generator functions are defined with the def keyword like a regular function, 
    but instead of using return statements, it uses yield statements to produce
    a series of values.
"""

# Define a generator function
def square_generator(limit):
  num = 1
  while num <= limit:
    yield num ** 2
    num += 1

# Use the generator to iterate over squares
for square in square_generator(5):
  print(square)