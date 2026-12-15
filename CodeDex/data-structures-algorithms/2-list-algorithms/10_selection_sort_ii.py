"""
Task Instructions:
    Now try to sort element values from small to large into place in the sequence of index 0, 1, 2...so on
    by swaping the current value in each index with the smallest value in the unsorted portion of the list
    bascially repeating what was done in 9_selection_sort_i.py
"""



input_list = [8, 15, 4, 2]
print(f'Original List: {input_list}')

def swap(input_list, index1, index2):
  temp = input_list[index1]
  input_list[index1] = input_list[index2]
  input_list[index2] = temp
  return input_list

for j in range(len(input_list)):
  lowest_index = j
  # the 1st index of unsorted elements
  for i in range(j, len(input_list)):
    if input_list[i] < input_list[j]:
       lowest_index = i
    swapped_list = swap(input_list, lowest_index, j)

print(f'Swapped List: {swapped_list}')


