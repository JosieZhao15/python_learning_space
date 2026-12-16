"""
Algorithms:
    At its core, an algorithm is a step-by-step procedure that takes some input and produces an output.
    For TikTok's algorithm, we might have:
        Input: Data associated with your account, like:
            👀 Videos you've watched
            ⏰ How long you watched them
            💖 Your likes and follows
        Output: A video that the algorithm predicts you'll enjoy.
    
    Some algorithms are tricky to evaluate for correctness. For TikTok's algorithm, how do they know
    if the best possible video was recommended? Could there have been a better choice? And how do they define “best”?
    The amount of time you watched the video? Whether or not you followed the account? These are complex questions,
    but thankfully, many other algorithms are much easier to evaluate.

Example 1 - Shortest Path Algorithms:
    Imagine you’re meeting a friend at a restaurant and need the fastest route. You open Google Maps, enter the address,
    and get directions. What’s happening behind the scenes?
        Input:
            The starting location, the ending location, possible roads, traffic conditions, etc.
        Output:
            The quickest route.
        Correctness Evaluation:
            The recommended route should take the smallest amount of time. It will be somewhat difficult to prove
            that the algorithm gave you the best route out of all possible routes, but it is possible!

Example 2 - Sorting Algorithms:
    You’ve just downloaded the final version of your resume. Unfortunately, your Downloads folder is a mess with 500+ files,
    all sorted by size. To find your resume quickly, you sort by name.
        Input:
            An unordered list of file names.
        Output:
            An alphabetized list of file names.
        Correctness Evaluation:
            This is an easier algorithm to evaluate for correctness. If the output list isn't correctly alphabetized,
            then the algorithm isn't correct!

For an algorithm to be truly correct, it must work for all possible inputs. For example, consider a sorting algorithm.
If a sorting algorithm correctly sorts the list ['c', 'b', 'a'], but mysteriously fails at sorting the list ['d', 'b', 'a'],
then there is a mistake! It can be tricky to prove that an algorithm is correct for all possible inputs, but keep that in mind
as you continue through this course.
"""

"""
Task Instruction:

Let's do a quick demo of a sorting algorithm.

Instead of using a built-in method like .sort(), we've provided you with a sorting algorithm in the editor – don’t worry about how the code works just yet. In this exercise we'll only look at the input and output.

Take a look, there's an insertion_sort() function that takes in a list and sorts it.

Run the code once to see the algorithm correctly sort the [5, 3, 8, 4, 2, 10] list.

Bonus Part:

There's actually a small problem with this algorithm! It works for some lists (like [5, 3, 8, 4, 2, 10]), but it doesn't work for all lists!

Try to "break" the algorithm by changing the values in the input_list list and see if you can get it so that the output is not sorted correctly. This might take a bunch of tries. Without knowing how the algorithm works, can you figure out when the algorithm fails?
"""



# version 1, contains small bug

def insertion_sort(arr):
  for i in range(1, len(arr)-1):  
    key = arr[i] # stores each iteration's index i's element value in key temporarily
    j = i - 1  
  
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
       
    arr[j + 1] = key  

  return arr

# Update the list below

input_list = [5, 3, 8, 4, 2, 10]

output_list = insertion_sort(input_list)
print(output_list)

"""
explanation for version 1:
    - for loop as a parent loop for the while loop: for loop iterates 4 times, because of range(1,5). it will run 4 times from 1 through 4.
    - while loop only continues when condition is true. it's comparing key with the number on its left, the key from each for loop iteration
    - if number on the left is bigger then key, assign arr[j] value, which is the left number value to key's index value. the key value is temporarily
      stored in key
    - the while loop keeps iterating, until j is out of the list, which is smaller than 0 index, the while loop condition fails
    - then the j index slop is assigned with key's value
    - then the for loop reiterates again, with the number 2...and continues and repeats, until the for loop finishes 4th iteration

think of this like, the key is taking turns among the values inside of the list from left to right. it starts with index 1.
the while loop is always comparing key with the number on its left, if bigger, assign left side number's value to key's index location.
Then repeat the loop, by comparing key with the left left side number, then left left left side number.
After the 1st while loop iteration, key is taken out of the list, stored temporarily in key, and keeps being compared to its left side number
one by one to the end
"""


# version 2, fixed bug in version 1

def insertion_sort2(arr):
  for i in range(1, len(arr)): # removed -1 from version 1, it was len(arr)-1
    key = arr[i]
    j = i - 1  
  
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
       
    arr[j + 1] = key  

  return arr

# Update the list below

input_list2 = [5, 3, 8, 4, 2, 10]

output_list2 = insertion_sort2(input_list)
print(output_list2)

"""
explanation for version 2:
    - removing -1 from the code len(arr)-1 would include the last index element from the list to also participate in the iteration loops
    - keeping the -1 would not allow the last element in the list to have a chance to be compared with the rest of the list as the key
    - which can result the largest element would be sorted in the index before the last index element. Meaning the very last index element
      will not be the biggest value, but the one to its left will be, because the last element never had a chance to be compared with all
      the numbers to its left, or the left left, so on

below is an example input list that would break version 1's sorting logics:
"""

def insertion_sort(arr):
  for i in range(1, len(arr)-1):  
    key = arr[i] # stores each iteration's index i's element value in key temporarily
    j = i - 1  
  
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
       
    arr[j + 1] = key  

  return arr

input_list = [100, 3, 8, 4, 2, 10]

output_list = insertion_sort(input_list)
print(output_list)