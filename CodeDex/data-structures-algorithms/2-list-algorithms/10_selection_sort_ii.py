"""
Task Instructions:
    Now try to sort element values from small to large into place in the sequence of index 0, 1, 2...so on
    by swaping the current value in each index with the smallest value in the unsorted portion of the list
    bascially repeating what was done in 9_selection_sort_i.py
"""



input_list = [8, 15, 4, 2]
print(f'Original List: {input_list}')

# Step 1 - swap index1 and index2 element value
def swap(input_list, index1, index2):
  temp = input_list[index1]
  input_list[index1] = input_list[index2]
  input_list[index2] = temp
  return input_list

# Step 2 - find the min index of unsorted portion of the list, find the index of min element value in that unsorted portion
for j in range(len(input_list)):
  lowest_index = j
  # the 1st index of unsorted elements
  for i in range(j, len(input_list)):
    if input_list[i] < input_list[j]:
       lowest_index = i
    swapped_list = swap(input_list, lowest_index, j)

print(f'Swapped List: {swapped_list}')




"""
Learning Notes:

this is built in 2 parts:
    - define the function that swaps the two indices' values
    - a nested for loop to find the two indice' values to put into the defined functions

part 1:
    simply change index1 value with index2's, and change index 2's value with index 1's.
    this is done by storing one of the indices value in a variable first,
    then use that variable to re assign value to the other index

part 2:
    find the smallest index location of the unsorted portion of the list.
    use a for loop, each iteration is the new smallest index location.

    find the smallest element's index location of the unsorted portition of the list.
    use a nested for loop to find the smallest value compared with the current smallest index's element value.
    the nested for loop compares every single element in the loop range (that starts with parent loop's iteration value),
    with the element value in the smallest index, and keeps re-writing the index location of the smallest element, as the loop
    keeps re-iterating
"""