"""
Yay! We've learned a lot about algorithmic efficiency and Big O notation!
These topics are often seen as one of the most challenging parts of Data Structures and Algorithms courses, 
so give yourself a pat on the back.

Here are some of the key takeaways from this chapter:
    - Big O notation is a shorthand way to describe the number of operations an algorithm does in the worst-case scenario.
    - Big O notation can be used to compare the efficiency of different algorithms – specifically when n, the size of the
      input is very large:
        - Constant: O(1)
        - Logarithmic: O(log(n))
        - Linear: O(n)
        - Log-linear: O(n * log(n))
        - Qadratic: O(n**2)
    - A key indicator of a quadratic algorithm is nested loops that loop over all n items in the input.
    - A key indicator of a logarithmic algorithm is a loop that eliminates half of the items in the input on each iteration.
      When calculating the number of operations an algorithm performs, we can drop all constants and lower-order terms when
      writing Big O notation. For example, 3x^2 + 1/2n will be O(n^2)
    - Big Omega (Ω) is used to describe the best-case runtime of an algorithm. Big Theta (Θ) is used to describe the
      average-case runtime of an algorithm. That being said, it is most common to use the worst-case runtime (Big O).
"""


"""
Task Instructions:
    Given a string, return the first duplicate character. For example, if your given string is 'Data Structures',
    your algorithm should return 'a', because that is the first character to appear more than once in the string..
    After completing your algorithm, write a comment describing the Big O efficiency. In this case, n should be the
    number of characters in the input string.
"""

input_string = 'Data Structures'
print(f'String: {input_string}')

def duplicate_character(input_string):
    count = 0
    for index in range(len(input_string)):
        key = input_string[index]
        for i in input_string[index+1:]:
            count = count + 1
            if key == i:
                return count, key

count, duplicate = duplicate_character(input_string)
print(f'First Duplicate Letter: {duplicate}')
print(f'Number of Searches: {count}')
print('I used a Quadratic Algorithm with O(n^2) effeciency. The Specific algorithm strategy is Linear Search in nested loops')

