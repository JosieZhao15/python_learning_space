"""
Sets:
    Sets are collections of unique items with no duplicates.
    They are an unordered collection of distinct elements.
    Each item in a set must be unique.
    
    Unlike lists or tuples, sets do not have an inherent order, making them perfect for scenarios where the sequence of the elements is not important.
    Sets are useful when dealing with unique elements and performing tasks such as:
        Working with a database of user profiles, each with a unique ID.
        Looking up only information with a unique tag attached to it.
        Searching for something and filtering out the results by category.
        This makes sets great for finding unique items or eliminating duplicates.

Creating Sets:
    set_example = {val1, val2, val3}
    fruits = {'🍎 apple', '🍌 banana', '🍊 orange'}

Using Sets:
    There are three methods in particular:
        .union(): Combines two or more sets and returns a new set.
        .intersection(): Returns a set of items common to two or more sets.
        .difference(): Returns a set of items found only in the calling set.

        set1 = {1, 2, 3, 4}
        set2 = {3, 4, 5, 6}

        # Union of sets
        union_result = set1.union(set2)

        # Intersection of sets
        intersection_result = set1.intersection(set2)

        # Difference of sets
        difference_result = set1.difference(set2)

        print(union_result)
        print(intersection_result)
        print(difference_result)

        # Output:
        # {1, 2, 3, 4, 5, 6}
        # {3, 4}
        # {1, 2}

Methods:
    .add()
    .remove()

    example below:
        my_set = {1, 2, 3}

        my_set.add(4)
        print(my_set) # Output: {1, 2, 3, 4}

        my_set.remove(2)
        print(my_set) # Output: {1, 3, 4}
"""


"""
Task Instructions:
    Create two sets representing your favorite fruits and your best friend's favorite fruits.
    Print the union of the two sets.
    Print the intersection of the two sets.
    Check if the same fruit is in both sets or see the <difference> in both sets.
"""

# My solution
fruits_a = {"apple", "banana", "cherry", "mango", "kiwi"}
fruits_b = {"banana", "kiwi", "grape", "pear", "plum"}

print(f'Union List: {fruits_a.union(fruits_b)}')
print(f'Intersection List: {fruits_a.intersection(fruits_b)}')

difference_in_a = fruits_a.difference(fruits_b)
difference_in_b = fruits_b.difference(fruits_a)
print(f'Difference List: {difference_in_a.union(difference_in_b)}')

# CodeDex
my_fruits = {'apple', 'banana', 'kiwi'}
friend_fruits = {'banana', 'orange', 'grape'}

union_result = my_fruits | friend_fruits
intersection_result = my_fruits & friend_fruits
difference_result = my_fruits - friend_fruits

print('Union:', union_result)
print('Intersection:', intersection_result)
print("My Fruits - Friend's Fruits:", difference_result)