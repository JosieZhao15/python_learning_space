"""
Constant-Time Algorithms:
    Constant-time algorithms (O(1)) are operations that take the same amount of time to finish regardless of
    how large your input data is. It doesn’t matter whether your list has 10 names, 100 numbers, or a million
    emojis – the algorithm will always do the same amount of work. Below is an example:

        def find_min(my_sorted_list):
            return my_sorted_list[0]

            
Can O(1) Algorithms Have Loops:
    Constant-time algorithms could have a loop, as long as the loop doesn't depend on the size of the list. For example,
    consider this very silly algorithm:

        def print_smallest_fifty_times(my_sorted_list):
            for i in range(50):
                # Print the smallest value
                print(my_sorted_list[0])

    Even though there’s a loop, it runs exactly 50 times, every time and it doesn’t matter what the size of the my_sorted_list is.
    That makes this a constant-time algorithm. You might be wondering: “Why don’t we call this O(50) instead of O(1)?” 
    Great question. In Big O, we ignore constants because they don’t matter as the input size grows. More on that soon!

    
Linear Algorithms:
    Linear algorithms (O(n)) do work based on how many items are in your list. You often see a loop in linear algorithms.
    For example, to find the minimum value in an unsorted list, we need to check every item:

        def find_minimum(numbers):
            # Assume the first number is the minimum to start
            min_value = numbers[0]

            # Loop through the rest of the list
            for num in numbers:
                if num < min_value:
                min_value = num
  
            return min_value

    This algorithm looks at every item once, so it's O(n).

Multiple Loops:
    Most linear algorithms will loop through the list once, but it's possible for a linear algorithm to loop through all
    items of the list two, three, or even hundreds of times. Suppose we want to count how many times the maximum number
    appears in a list. Here's how we could do this:
        - Loop through all elements to find the maximum value.
        - Then, loop through the list again to count the number of times that value appears.
    In Python, this would look something like this:
    
        def count_max_occurrences(numbers):

            # First loop: find the maximum value
            max_value = numbers[0]

            for num in numbers:
                if num > max_value:
                max_value = num

            # Second loop: count how many times the max appears
            count = 0

            for num in numbers:
                if num == max_value:
                count += 1

            return count
    
    Again, you might be wondering why we call this an O(n) algorithm. We loop through the list twice, so aren't we doing n+n,
    or 2n work? Why don't we say O(2n)? This is the same question that we had before – why is an algorithm that does 50 units
    of work called O(1) instead of O(50)? When thinking about Big O notation, we can remove all constants! This is because,
    as n gets very large, those constants become effectively irrelevant.

    If your algorithm loops through a list a constant number of times, it will be O(n). But if it loops through your list a
    variable number of times, we'll need to think deeper about that, and we’ll cover it in the next exercise!!
"""


"""
Task Instructions:
Create a list containing the names of 6 of your friends. Then, write the following two algorithms:

    Algorithm 1: Codédex has blessed the second and fourth names in the list!
        Write a function that prints those two names.
        Call this function to make sure it is working correctly! What is the efficiency of this algorithm?
    
    Algorithm 2: What name in your list comes first alphabetically? What name comes last alphabetically?
        Write a function that prints both of these names!
        Call this function to make sure it is working correctly. What is the efficiency of this algorithm?

"""

friends = ["Amy", "John", "Sarah", "Mike", "Lisa", "David"]

print(f'Friend Names: \n{friends}')

# Algorithm 1
def friend_names(input_list):
  return input_list[1], input_list[3]

index1_name, index3_name = friend_names(friends)

print('\n-----Constant Time Algorithm-----')
print(f'Second Name in the List: {index1_name}')
print(f'Fourth Name in the List: {index3_name}')
print('Algorithm Effeciency: Constant Time Algorithm, O(1)')


# Algorithm 2
def name_alphabetically(input_list):
  input_list.sort()
  last_index = len(input_list)-1
  return input_list[0], input_list[last_index]

alphabetically_first, alphabetically_last = name_alphabetically(friends)

print('\n-----Constant Time Algorithm-----')
print(f'Alphabetically Sorted Name First in the List: {alphabetically_first}')
print(f'Alphabetically Sorted Name Last in the List: {alphabetically_last}')
print('Algorithm Effeciency: Constant Time Algorithm, O(1)')


