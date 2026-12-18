"""
Pseudocode:
    Pseudocode is a plain-language, code-like outline of an algorithm or program that humans can read easily,
    even though a computer can't compile or run it. Think of it as a rough draft for your logic before you worry
    about semicolons, brackets, or language-specific rules
"""

"""
Task Instruction:
    Given each pseudocode block provided below, name out its effeciency.
"""


"""
Pseudocode 1

1 operation
For each item in the input list:
  1 operation
  1 operation
    For each item in the input list:
      For each item in the input list:
        1 operation
1 operation
"""
print('Pseudocode 1 is Cubic Algorithm, O(n**3)')


"""
Pseudocode 2

For each item in the input list:
  For log(n) items in the input list:
      For each item in the input list:
        1 operation
"""
print('Pseudocode 2 is Quadratic Logarithmic Algorithm, O(n**2 * log(n))')


"""
Pseudocode 3

For half the items in the input list:
  1 operation
For each item in the input list:
  1 operation
  For half the items in the input list:
    1 operation
"""
print('Pseudocode 3 is Quadratic Algorithm, O(n/2 + n*(1 + (n/2))), is simplified as O(n^2)')