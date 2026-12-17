"""
Time Complexity:

    Time complexity measures how an algorithm's runtime grows as the input size increases. ⏱️

    Simply put, it describes how much longer an algorithm takes to run as it preocesses more data.

    We use Big O notation to describe time complexity. It's the shorthand that we use for talking about how quickly (or slowly!) an algorithm takes to run.

    In mathmatics: Big O notation describes the growth rate of a math function.
    In CS: Big O notation is used to analyze an algorithm's the worst-case time complexity. ✅
    Once you get the hang of it, you can compare algorithms like this:

    "Algorithm 1 is O(n), while Algorithm 2 is O(n 
    2
    ), so Algorithm 1 is more efficient!"

What is N:
    The variable n usually represents the size of the input.

    Let’s say you’re searching for a number in a list using linear search. Linear search starts at the beginning of the list and checks each item one by one.

    If your list has 10 items, it might take up to 10 checks.
    If your list has 100 items, it might take up to 100 checks.
    If we generalize this, a list of size n takes, n checks. We'd say this algorithm is O(n), pronounced “O of n”. It grows linearly with the size of the list.

    Now think back to Selection Sort. It makes roughly n**2
    comparisons to sort a list:
        10 items required 100 comparisons.
        100 items required 10,000 comparisons.
    So n items → n**2 comparisons. We can simplify this to say that it has a time complexity of O(n**2). Not as efficient!

    One great way to understand Big O is to visualize it.

    Here’s a graph showing how different functions grow:

    On the x-axis, we have the size of the input (n).
    On the y-axis, we have how much work the algorithm does.
    Let's focus on a few examples:

    The O(n) line grows steadily.
    The O(n**2) line grows faster. Even small increases in input lead to big increases in work.
    The O(2**n) line is even less efficient.
    If you’re ever unsure which algorithm is faster, just plug in a big number for n. Remember, we only care about the efficiency of an algorithm when n is huge!

    If you're unsure how to say Big O expressions, here’s how to pronounce a few:

    O(n) → “Oh of N”
    O(n**2) → “Oh of N squared”
    O(n∗logn) → “Oh of N log N”

From Theory to Code:
    We've developed a basic understanding of what algorithm efficiency and Big O notation is, but the next step is to learn how to identify these concepts in code.

    How can you tell whether your Python code is O(n) or O(n**2)?
    Can you make small optimizations to algorithms?
    What in the world does O(log(n)) or O(n∗log(n)) even mean?
    Fear not! In this chapter, we'll explore some specific algorithms to answer these questions.
"""


"""
Task Instructions:
    Inside the editor, we’ve started a calculator to help you compare different Big O functions. We've written 3 functions for you.

    First, run the code to see how much "work" each function does for a given input size.

    Try changing the value of example_size to something like 50 or 100. Look at how the amount of work changes for each Big O type.

    Then, write two functions of your own:

    o_of_n_squared(): Should return the squared value of n.
    o_of_two_to_the_n(): Should return 2**n
    
    Lastly, add a test for each of your functions at the bottom of the code. Which function grows fastest as n increases?
"""

import math

example_size = 1000

def o_of_one(input_n):
  # Algorithms of O(1) run in constant time.
  # No matter the size on n, they always do a constant amount of work
  return 1

def o_of_n(input_n):
  # Algorithms of O(n) run in linear time. As n grows, the amount of work grows at the same rate
  return input_n

def o_of_log_n(input_n):
  # Algorithms of O(log(n)) run in logarithmic time. As n grows, the amount of work grows by log_2 of n
  return math.log2(input_n)

# Write your two functions here 💖

def o_of_n_squared(input_n):
  return input_n ** 2

def o_of_two_to_the_n(input_n):
  return 2 ** input_n

# Testing the functions
print(f'N = {example_size}')
print('-------------')
print(f'Constant time: {o_of_n_squared(example_size)}')
print(f'Linear time: {example_size}: {o_of_one(example_size)}')
print(f'Logarithmic time: {o_of_log_n(example_size)}')

# Test your two functions here 💖
print(f'Quadratic time: {o_of_n_squared(example_size)}')
print(f'Exponential time: {o_of_two_to_the_n(example_size)}') #grows fastest as n increases