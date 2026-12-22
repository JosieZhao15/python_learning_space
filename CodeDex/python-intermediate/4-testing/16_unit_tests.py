"""
Unit Tests:
    A unit test is a way to test a small, individual piece of your code (usually one function)
    to make sure it behaves the way you expect. Think of it as checking whether each individual
    building block of your program works correctly before combining everything into a larger program.

unittest Framework:
    unittest is a built in module
"""

import unittest

"""
unittest Methods:
    .assertEqual - checks if two inputs equal to each other x == y
    .main - built in test runner entry point

"""


"""
Task Instructions:
    1) create a add_numbers() function that takes two numbers as input and returns their sum.
    2) run the code below on terminal 
"""
import unittest

def add_numbers(a, b):
  return a + b

class TestAddition(unittest.TestCase): # class is used as a test container, this creates a class instance

  def test_add(self): # self refers to the object, which is unittest.TestCase.assertEqual
    result = add_numbers(3, 4)

    # Define the expected result
    expected_result = 7
    self.assertEqual(result, expected_result)

if __name__ == '__main__':
  unittest.main()

"""
In the code above, class is used as a test container. In other words, it's creating a class
called TestAddition that inherits the testing functionality from Python's built-in unittest.TestCase class

By inheriting unittest.TestCase, it gives your class access to useful testing methods, such as:
- self.assertEqual()
- self.assertTrue()
- self.assertFalse()
- self.assertNotEqual()

In regular OOP, you might write:
"""
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

my_dog = Dog("Mochi", 3)

"""
But in your testing code, you don't explicitly create an object.
Why? Because unittest creates the object for you.
When you run your tests, unittest essentially does something conceptually similar to:
"""
test = TestAddition()
test.test_add()



"""-------------------------------------------------"""
"""
This unit test inside of a class, acts similar to an OOP code block.
The differences are:
    1) class instance is defined automatically, unlike OOP, it'd use an initializer inside the class
    2) def test_add() is a method inside of the class, just like a regular function method defined inside OOP class
    3) a class attribute value is passed from the later code if statement with unitest.main()
    4) the test method defined inside the CaseTest class must starts with prefix test_
"""


import unittest

def add_numbers(a, b):
  return a + b

class TestAddition(unittest.TestCase): # class instance is created

   # test_add() is a class method, just like what's used in OOP
  def test_add(self): # self refers to the object, which is unittest.TestCase.assertEqual
    result = add_numbers(3, 4)
    expected_result = 7
    self.assertEqual(result, expected_result)

if __name__ == '__main__':
  unittest.main()