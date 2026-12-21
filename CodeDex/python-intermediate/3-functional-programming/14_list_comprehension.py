"""
List Comprehension:
    List comprehensions can transform data, filter elements, and even create nested lists. In functional programming, 
    they let us transform list data concisely and expressively. Code example:

    [expression for item in dataset if condition]

    - The expression is applied to each item.
    - A for..in statement loops through each item.
    - An optional if condition can filter out items.

    it's the same as a for loop, see below
       for item in dataset:
            if condition:
                expression
"""


"""
Task Instructions:
    Create a list comprehension that filters the even numbers.
    Print the original range and the list of even numbers.
"""

import random

numbers = [random.randint(1, 100) for _ in range(10)]
print(f'\nNumbers List: {numbers}')

even_numbers_filter = [number for number in numbers if number % 2 == 0]
print(f'\nEven Numbers: {even_numbers_filter}')