"""
Return Value:
The return keyword is used to terminate a function and output a value
When we don't add it, Python will implicitly return the default value, None, as the return value.

Print Vs Return:
Well, print() functions can be anywhere in the program — inside or outside of a function, whereas return is the output of a function; you don't need to print out whatever you are returning.
As a rule of thumb:
    - Use return in a function when you want to send value(s) from one point in the code to another.
    - Use print() in a function when you want to display some text to the user.
"""

"""
Task

Let's try a classic Computer Science project: simple calculator program! 🔢

Create a calculator.py program and define these five functions:

add(a, b) that adds two numbers a and b.
subtract(a, b) that subtracts two numbers a and b
multiply(a, b) that multiplies two numbers a and b.
divide(a, b) that divides two numbers a and b.
exp(a, b) that takes a to the exponent (or power) of b.
Make sure to return the result in each function definition.

Test your calculator by calling each function once to make sure that it works!
"""

def calculator1(a, b):
  add_value = a + b
  return add_value

def calculator2(a, b):
  subtract_value = a - b
  return subtract_value

def calculator3(a, b):
  multiply_value = a * b
  return multiply_value

def calculator4(a, b):
  divide_value = a / b
  return divide_value

def calculator5(a, b):
  exp_value = a ** b
  return exp_value


print(calculator1(3, 2))
print(calculator2(3, 2))
print(calculator3(3, 2))
print(calculator4(3, 2))
print(calculator5(3, 2))