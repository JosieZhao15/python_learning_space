"""
Worst Case: O(n)
    in the case of linear search,if to search a song list, and target song is in the last 
    index location, this linear search would take the longest

Best Case: Ω(1) Omega
    if the song is the first in the list, in index 0
    the linear search would take the least amount of time

Average Case: Θ(n) Theta
    In the case of linear search, the target could be anywhere in the list. Sometimes it's in the front half,
    and sometimes it's in the back half. On average, you need to search about half the list to find the target.
    This is n/2 operations, but as usual, we drop the constants, so the average case efficiency is Θ(n).

When to Use O, Omega, or Theta?
    In most real-world situations, (like building apps or prepping for technical interviews, we care most about the worst case.
    While it can be nice to occasionally get lucky and have an algorithm run closer to its best-case efficiency, it's often
    better to think about the worst possible scenario. Why? Because one bad user experience can turn people away. Even if your
    algorithm is usually fast, it’s the slowest possible scenario we want to protect against.
"""


"""
Task Instructions
    We've created a list with the numbers 1 through 10. Every time the program runs, the list is shuffled.
    Your job is to:
        Write a linear search function to find the number 5.
        Keep track of how many items you check before you find it.
        Print that number.
    Try running your code a few times. Sometimes you’ll find 5 right away. Other times... not so lucky.

    Bonus: Put your search inside a loop that runs 1000 times. Each iteration of your loop should:
        Shuffle the list
        Run linear search
        Track how many checks it takes
    At the end, print the average number of operations it took to find 5. You’ll get a feel for the average-case behavior!
"""


import random

my_list1 = [1, 2, 3, 4, 5 ,6 ,7, 8, 9, 10]
random.shuffle(my_list1)
print('\n----- Single Shuffle Algorithm -----')
print(f'Shuffled List: {my_list1}')


# Solution 1 - single shuffle to find target number
def linear_search(input_list, target_number):
    count = 0
    for number in input_list:
        count = count + 1
        if number == target_number:
            return count

print(f'It took {linear_search(my_list1, 5)} number of searches')


# Solution 2 - shuffle 1000 times, and calculate the average number of searches it took among the 1000 tries
print('\n----- 1000 Shuffle Algorithm -----')
my_list2 = [i for i in range(1,11)]
print(f'Input List: {my_list2}')

def linear_search_1000(input_list, target_number):
    counts = [] # use a list to record the 1000 tries
    for shuffles in range(1000):
        random.shuffle(input_list)
        count = 0
        for number in input_list:
            count = count + 1
            if number == target_number:
                counts.append(count)
                break
    return sum(counts) / len(counts)

print(f'It took {linear_search_1000(my_list2, 5)} average number of searches among the 1000 shuffles')
            