"""
Logarithmic Algorithms:
    For example, 2**3 = 8
    What power do we need to raise 2 to in order to get 8? That’s where logarithms come in!
    Logarithms answer the question: "How many times do I need to double/halve?" 🪵

    
Logarithmic Time:
    What does O(log(n)) mean for time effeciency?
        - for O(log(8)) that's 3 units of work
        - for O(log(16)) that's 4 units of work
        - for O(log(1,000,000)) that's about ~20 units of work
    In general, logarithmic algorithms are very efficient!

    
Logarithmic Algorithms in Practice:
    Binary search is a common example of Logarithmic Algorithm. Binary Search divide a list into half based on searched
    element value compared with the half portion being searched. For example, a list of 1-10, to find 2, first cut the list
    into half, only focus on left half because 2 is smaller than 5, so on.

    
Example Code:
    def binary_search(arr, target):
        low = 0
        high = len(arr) - 1
        checks = 0

        while low <= high:
            checks += 1
            mid = (low + high) // 2

            if arr[mid] == target:
                print(f'Found in {checks} checks!')
                return mid  # Found it!
            elif arr[mid] < target:
                low = mid + 1  # Search the right half
            else:
                high = mid - 1  # Search the left half
        print(f'Not found after {checks} checks.')
        return -1  # Target not found

    This uses a "while loop" instead of a "for loop" because we don't know how many times we need to loop or iterate.
    If using a "for loop" with a fixed number of loops, it could prematurely end the loop, before finding the target value.


Combining Logarithmic and Linear Time:
    One of the more confusing Big O categories is log-linear, or O(n * log(n)).
    It's doing log(n) units of work, and repeat that whole process n times.

"""

# Merge Sort code example below
import random
input_list = [random.randint(1, 100) for _ in range(5)]
print(input_list)

# Step 1 - divide the list into individual element
def merge_sort(arr):
  if len(arr) <= 1:
    return arr

  mid = len(arr) // 2
  left = merge_sort(arr[:mid]) # uses division again by calling merge_sort()
  right = merge_sort(arr[mid:])

  # after each element broken into a list, now returns merge() function  
  return merge(left, right)

# Step 2 - merge() function starts to run after merge_sort() function returns it
def merge(left, right):
  merged = []
  i = 0
  j = 0

  # Pick the smaller front element from left or right
  while i < len(left) and j < len(right):
    if left[i] <= right[j]:
      merged.append(left[i])
      i += 1
    else:
      merged.append(right[j])
      j += 1

  # Append any remaining elements
  merged.extend(left[i:])
  merged.extend(right[j:])
  return merged

print(merge_sort(input_list))



"""
Task Instructions:
    Let's get a bit more familiar with logarithms in Python.
    The math library has a few log functions:
        - math.log that takes a value and a base. For example, math.log(16, 2) is the equivalent of log2(16)
        - math.log2 takes just a value. It always uses 2 as the base. For example, math.log2(16)
    Practice using each of these functions to print the value of log2(100)
"""

import math

def logarithmic_algorithm(input_value):
  return math.log(input_value, 2)

print(logarithmic_algorithm(100))