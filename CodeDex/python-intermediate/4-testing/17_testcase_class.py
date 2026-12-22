"""
TestCase Class:
    Python's unittest framework uses a special TestCase class to organize and execute individual test methods
    below are a few commonly used methods:
        - assertEqual(a, b)
        - assertNotEqual(a, b)
        - assertTrue(x)
        - assertFalse(x)
        - assertIsNone(x)
        - assertIsNotNone(x)
    Test methods within a TestCase class are prefixed with test_ and are automatically discovered
    and executed by the unittest framework.
"""

# Syntax example for TestCase Class
import unittest

# Function to test: add two numbers
def add(a, b):
  return a + b

# Test case class for testing the add function
class TestAddition(unittest.TestCase):

  # Test methods would be here, method prefix must starts with test_
  def test_method_name(self):

#checks if the test file is being run:
if __name__ == '__main__':
  unittest.main() #method and executes the test methods within the class




"""
Task Instructions:
    - given the following functions write tests for them
    - create a new file called string_utils.py for the functions
    - create a new file called test_string_utils.py for the tests
"""

def reverse_string(s):
  return s[::-1]

def capitalize_string(s):
  return s.capitalize()

def is_capitalized(s):
  return s[0].isupper()

