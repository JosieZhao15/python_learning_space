"""
.assertRaises()
    can be used to return errors if the unittest.TestCase assertion logic fails
    code example below:

    def test_word_in_text(self):
        text = 'Hello, World!' 
        self.assertIn('World', text)

    # Passing a non-string will raise a TypeError
    # TypeError is a built in exception class
        with self.assertRaises(TypeError):
            self.assertIn('World', 123)
"""

"""
Task Instructions:
    1) create a TestUnexpected class inheriting from unittest.TestCase.
       Inside the test class, write test methods to validate different scenarios of the two functions.
    2) For get_sqrt(), a test for: Validate the function works properly (e.g., get_sqrt(144) returns 12).
    3) For get_sqrt(), a test for: Check that taking the square root of a negative number raises a ValueError.
    4) For divide(), a test for: Validate the function works properly (e.g., divide(144, 12) returns 12).
    5) For divide(), a test for: Check that dividing by zero (0) raises a ZeroDivisionError.
"""



import unittest
import math

def get_sqrt(n):
  return math.sqrt(n)

def divide(a, b):
  return a / b


# task 1
class TestUnexpected(unittest.TestCase):

    # task 2
    def test_get_sqrt_valid(self):
        result = get_sqrt(25)
        expected_result = 5
        self.assertEqual(result, expected_result)

    
    # task 3
    def test_get_sqrt_ValueError(self):
        with self.assertRaises(ValueError):
           get_sqrt(-1)
    # task 3 test did not fail with -1 input, because the test is checking if the function
    # is working properly, which includes the function gives ValueError when input is negative numbers


    # task 4
    def test_divide_valid(self):
       result = divide(50, 2)
       expected_result = 50/2
       self.assertEqual(result, expected_result)


    # task 5
    def test_divide_ZeroDivisionError(self):
       with self.assertRaises(ZeroDivisionError):
          # ZeroDivisionError is a Python built in exception class
          # Python's built in division operator enforces the math rule,
          # and ZeroDivisionError receives the error if the division is against math rules
          divide(10, 0)
    # task 5 test did not fail, because it's checking if the function divide() would raise
    # ZeroDivisionError in the case the divisor is 0, so the function did give that error
    # so the test passed successfully, meaning, the function did give ZeroDivisionError

    
if __name__ == '__main__':
  unittest.main()