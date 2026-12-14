"""
Algorithmic Efficiency:
    When designing algorithms, efficiency is just as important as correctness. An algorithm that always finds the right answer isn’t useful if it takes forever to get there!
    Let's play a game – I'm thinking of a number between 1 and 100. Your job is to guess it! Each time you guess, I’ll tell you if you’re too high or too low.
    Here are two different strategies:

        Algorithm 1: Guess 1. If that's wrong, guess 2. If that’s wrong, guess 3... Keep going until you find the number.
        Algorithm 2: Guess the middle number - 50. If it’s too high, eliminate everything from 50 to 100 and guess halfway through the remaining numbers (25). If 50 is too low, eliminate 1 to 50 and guess 75. Keep repeating this process until you find the number.
    
    Both of these algorithms are correct. They will both eventually find the right number. However, the second algorithm is much more efficient. If you’re guessing between 1 and 100:
    Algorithm 1 could take up to 100 guesses. 🐢
    Algorithm 2 never takes more than 7 guesses! 🐇

Time Complexity:
    Time complexity is a way to measure how fast an algorithm runs as the input size (n) grows.
    Instead of measuring clock time in seconds—which changes depending on whether you run code on your MacBook, a phone, or a slow server.
    time complexity counts how many basic steps or operations the algorithm performs relative to n.

The Worst Case Scenario:
    The amount of work an algorithm performs sometimes changes based on the input! For example, in our number guessing game, if the correct number happens to be 1,
    then the first algorithm will solve the problem in fewer guesses than algorithm 2. I got lucky! Usually, when thinking about algorithmic efficiency, we're pessimists.
    We only care about how algorithms perform in the worst-case scenario. How good are they when they get as unlucky as possible?

Big Numbers Matter:
    How would these two algorithms compare if you were guessing a number between 1 and 10? In that case, the algorithms are pretty similar – using Algorithm 2 only saves you a few guesses.
    But what if you're guessing a number between 1 and 10 billion? In that case, Algorithm 2 will save you billions of guesses in the worst-case scenario.
    That’s why efficient algorithms are so important. As the input size grows, the difference between a good algorithm and a bad one can mean seconds versus hours of computing time!

"""


"""
Task Instructions:

We've implemented two number-guessing algorithms in Python:

linear_search() (Algorithm 1)
binary_search() (Algorithm 2)
For now, don’t worry about how these algorithms work—just focus on their results.

Step 1: Compare Their Performance

Run the code multiple times. Each time, a new secret number between 1-100 is chosen.
Look at the number of guesses each algorithm takes to find the secret number.
Did linear_search() ever get lucky and find the number faster than binary_search()?

Step 2: Increase the Range

Scroll to the bottom of the code and find the variable range_high.
Change range_high to a much larger number, like 100000. This means the secret number will now be between 1 and 100000.
Run the code a few times and compare the number of guesses.
How do the two algorithms perform now? There should be a clear winner!
"""


import random

# Algorithm 1
def linear_search(arr, target):
    guesses = 0
    for i in range(len(arr)):
        guesses += 1  # Counting each guess
        if arr[i] == target:
            print(f"Found {target} in {guesses} guesses using linear search.")
            return i
    print(f"{target} not found after {guesses} guesses using linear search.")
    return -1
    # return -1 means -1 index position on the list, which search has failed, cause -1 doesn't exist
    # this essentially acts as, if i != -1 return i, otherwise return -1
    # the return -1 is a good practice cause it keeps the return result as an integer data type

# Algorithm 2
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    # this line is a shortcut in python, it's the same as:
        # left = 0
        # right = len(arr) - 1
    guesses = 0  # Counting guesses

    while left <= right:
        guesses += 1
        mid = (left + right) // 2

        if arr[mid] == target:
            print(f"Found {target} in {guesses} guesses using binary search.")
            return mid
        elif arr[mid] < target:
            left = mid + 1 
            # if target is on the right side of mid, moves mid to 1 index to its right as the new search range starting point
        else:
            right = mid - 1

    print(f"{target} not found after {guesses} guesses using binary search.")
    return -1

# Change these values
range_low = 1
range_high = 100

numbers = [i for i in range(range_low, range_high + 1)]
random_num = random.randint(range_low, range_high)

print(f"Your secret number is {random_num}")

linear_search(numbers, random_num)
binary_search(numbers, random_num)
