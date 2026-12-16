"""
Efficiency:
    How much "work" does selection sort do? How many times does it compare one value to another? Answering these questions starts to get a bit complicated because of the nested loops, but let's break the problem into smaller chunks.

    ## Comparisons on the First Pass
    On the first pass, selection sort scans the entire list to find the smallest number.

    For example, in [8, 15, 4, 2]:

    Compares 8 to 15 → 8 is smaller
    Compares 8 to 4 → Update smallest to 4
    Compares 4 to 2 → Update smallest to 2
    That’s 3 comparisons for a list of 4 items. More generally, for a list of size n, we make n-1 comparisons in the first pass.

    ## Comparisons on Other Passes
    n-1 comparisons are made on the first pass through the list, but after that, things get a bit quicker. Finding the smallest number on the second pass only makes 2 comparisons:

    Compare 15 to 4
    Compare 4 to 8
    So on the second pass, we make n-2 comparisons.

    The third time through, we would only make n-3 comparisons, and so on.

    This means that the total number of comparisons is:

    (n−1)+(n−2)+(n−3)+…+1
    That’s a tricky formula, but don’t worry – we’ll explore this further in the next chapter.


Bubble Sort
    Bubble sort works by swapping adjacent elements if they are out of order. 🫧
        Compare the first two values. Swap if needed.
        Compare the next two values. Swap if needed.
        Repeat 1-2 until the largest value "bubbles" to the end. One item is sorted. ✅
    It then repeats that process again. The second largest item bubbles up to the second to last item in the list.
    Bubble sort repeats this process once for each item in the list, resulting in a perfectly sorted list.

    This algorithm also makes roughly n² comparisons. It makes n comparisons as it bubbles an item to the end of the list,
    and then repeats that process n times.


Insertion Sort
    Insertion sort builds a sorted section of the list, one item at a time:

    Start with the first item – it's already sorted.
    Pick the next item and insert it into the correct position.
    Repeat until all items are sorted.
    This also ends up being roughly n² comparisons! In order to place an item in the sorted portion of the list,
    we need to walk through the entire sorted list (~n comparisons). And we do this n times.

"""


"""
Task Instructions:
    We've implemented selection sort, bubble sort, and insertion sort.

    Run the code to see the number of comparisons each algorithm makes on the given list of size 10.
    Then, edit the 10 on line 4 to change the size of the list.
    Observe how the number of comparisons changes with the size of the list. The larger the list, the closer the number
    of comparisons will be to n².
    Copy and paste this over:
"""


import random

# Generating a random list of 10 numbers
random_numbers = [random.randint(1, 1000) for _ in range(10)]
print("Unsorted numbers")
print(random_numbers)

def selection_sort(input_list):
  count = 0
  for i in range(len(input_list)):  
    # Assume the first unsorted element is the smallest
    min_index = i
    for j in range(i+1, len(input_list)):
      count += 1
      if input_list[j] < input_list[min_index]:  
        min_index = j  
       
    # Swap the found minimum element with the first unsorted element
    input_list[i], input_list[min_index] = input_list[min_index], input_list[i]
   
  print(f"Selection Sort did {count} comparisons")
  print(input_list)
 
def bubble_sort(input_list):
  n = len(input_list)
  count = 0  
  for i in range(n):  
    # Last i elements are already sorted, so we don't check them
    for j in range(n - 1 - i):  
      count += 1
      if input_list[j] > input_list[j + 1]:  
        # Swap elements if they are in the wrong order
        input_list[j], input_list[j + 1] = input_list[j + 1], input_list[j]
       
  print(f"Bubble Sort did {count} comparisons")
  print(input_list)
 
def insertion_sort(input_list):
  count = 0
  for i in range(1, len(input_list)):  
    key = input_list[i]  
    j = i - 1
       
    # Move elements that are greater than 'key' one position ahead
    while j >= 0 and input_list[j] > key:
      count += 1
      input_list[j + 1] = input_list[j]
      j -= 1
       
    input_list[j + 1] = key  # Insert 'key' at the correct position
   
  print(f"Insertion Sort did {count} comparisons")
  print(input_list)

print('\n---------- SELECTION SORT ----------------')
selection_sort(random_numbers.copy())

print('\n---------- BUBBLE SORT ----------------')
bubble_sort(random_numbers.copy())

print('\n---------- INSERTION SORT ----------------')
insertion_sort(random_numbers.copy())