"""
Pure Functions:
    A pure function is a function whose output derives solely from its input values
    code examples:
        def impure_squared(number):
            result = number ** 2
            print('The square of', number, 'is', result)
            return result

        def pure_squared(number):
            return number ** 2

Task Instructions:
    Now that you can tell the difference between pure and impure functions, let’s try it out.
    Create a pure function to calculate the area of a circle given its radius.

    1 - Define a calculate_circle_area() function that takes the radius of the circle as input.
    2 - Compute the area of the circle using the formula: area=π*r^2
    3 - Return the result.
"""

import math

def calculate_circle_area(radius):
    area = math.pi * (radius**2)
    return area

print(calculate_circle_area(8))