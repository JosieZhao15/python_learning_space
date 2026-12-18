"""
The Math Behind Small Improvements:
    You might notice that the inner loop doesn't actually run n times. After we move the smallest item to the front,
    we don’t have to look at it again. This means that we only need to check n−1 items the next time through.
    And then n−2 times after that, and so on.
        This gives us:
            n+(n−1)+(n−2)+…2+1

        This is a well-known summation that is equal to:
            (n**2 - n) / 2
 
    We know that when considering Big O notation, we can drop constants, so we can get rid of the 2 in the denominator,
    giving us n**2 − n. But it turns out that we can also remove the lower-order terms for the same reason. In this example,
    the −n term doesn't actually matter in the grand scheme of things. The highest-order term, n**2, will completely dominate
    lower-order terms, meaning that we can just ignore all of those terms.

    For example:
        n**2 − n units of "work" → O(n**2)
        n**3 + 200n^2 - 50 units of "work" → O(n**3)
        3n**5 + n**3 units of "work" → O(n**3)

    When considering the efficiency of an algorithm, drop the constants and lower terms!

    
A Practical Example of Dropping Lower-Order Terms:
    All of this math might start to become a little confusing. After all, what would an algorithm even look like that does 
    n**3 + 200n^2 - 50 units of "work"? Let's take a step back from all this math and consider a practical example of an
    algorithm that has a variety of terms. Let’s say you’re trying to sort your phone’s contact list, then find all the names
    that start with “L.” Here’s how that might work:

        - First, we sort the list with selection sort = O(n**2)
        - Then, we loop through and check for names starting with "L" = O(n)
    
    So the total work is n**2 + n, but remember, Big O notation only cares about the biggest terms. So our efficiency is
    just O(n**2) That sorting step dominates everything else!

"""


"""
Task Instructions:

    Let's write a linear search in Python! We've written an example algorithm that does n**2 work.
    Begin by running the code to see that, when given a list of size 20, the algorithm outputs 20**2, or 400.
    Write your own algorithm that uses loops to produce n**4 units of work, and then test it. For a list of
    size 20 it should output 160000!

    Feel free to change the size of the list to experiment, but be warned that if you make the list too big,
    your program will probably hang. n**4 is a lot!
"""

import random

input_list = [random.randint(1, 100) for _ in range(20)]
print(f'Input List: {input_list}')
    # alternative way for creating a list:
"""
    size_of_list = 20
    my_list = [i for i in range(size_of_list)]
"""


# O(n**2) Algorithm
def quadratic_algorithm(input_list):
    count = 0
    for i in range(len(input_list)):
        for j in range(len(input_list)):
            count = count+1
    return count

print('\n-----Quadratic Algorithm O(n**2)-----')
print(f'It Outputs {quadratic_algorithm(input_list)} Units of Work')


# O(n**4) Algorithm
def quartic_algorithm(input_list):
    count = 0
    for a in range(len(input_list)):
        for b in range(len(input_list)):
            for c in range(len(input_list)):
                for d in range(len(input_list)):
                    count = count+1
    return count

print('\n-----Quartic Algorithm O(n**2)-----')
print(f'It Outputs {quartic_algorithm(input_list)} Units of Work')