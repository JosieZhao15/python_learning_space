"""
Task Instructions:
    We've given you the solution code from the exercise where you completed selection sort, but it only works once!

    def swap(input_list, index_1, index_2):
    temp = input_list[index_1] # Using temp so we don't lose the original value at index_1
    input_list[index_1] = input_list[index_2]
    input_list[index_2] = temp
    return input_list # Make sure to return the swapped list

    # Turn this into a function 💖
    for j in range(len(my_list)):
    lowest_index = j # Lowest index now starts at j
    for i in range(j, len(my_list)): # i now starts at j rather than 0
        if my_list[i] < my_list[lowest_index]:
        lowest_index = i
    my_list = swap(my_list, lowest_index, j) # Swapping with position j rather than 0

    Turn this code into a function named selection_sort() that takes a list as a parameter and returns the sorted list.

    Then, use that function on at least 2 different lists to make sure it is working correctly!
"""


# insertion sorting
print('\n--------Insertion Sorting Algorithm--------')
import random
input_list1 = [random.randint(1, 100) for _ in range(10)]
print(f'Unsorted List: {input_list1}')

def insertion_sort(input_list1):
  count = 0

  for i in range(1, len(input_list1)):
    key = input_list1[i]
    j = i - 1
    while j >= 0 and key < input_list1[j]:
      count = count+1
      input_list1[i] = input_list1[j]
      j = j - 1
    input_list1[j+1] = key

  return input_list1, count

input_list1, count = insertion_sort(input_list1)
print(f'Sorted List: {input_list1}')
print(f'Took {count} number of iterations')



# selection sorting
print('\n--------Selection Sorting Algorithm--------')
import random
input_list2 = [random.randint(1, 100) for _ in range(10)]
print(f'Unsorted List: {input_list2}')

def selection_sort(input_list2):

  for i in range(len(input_list2)):
    min_index = i
    
    for j in range(min_index+1, len(input_list2)):
      temp = input_list2[min_index]
      if input_list2[min_index] > input_list2[j]:
        input_list2[min_index] = input_list2[j]
        input_list2[j] = temp
        min_index = min_index + 1
  
  return input_list2

print(selection_sort(input_list2))