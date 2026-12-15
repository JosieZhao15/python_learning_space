"""
How Does Selection Sort Work:
    Imagine you shuffle a deck of cards and lay them out in a row. How would you sort them from lowest to highest? 🃏
    One is the following algorithm:
        - Find the lowest card in the row and move it to the front.
        - Find the next lowest card and place it right after the first.
        - Keep repeating this process until the entire row is sorted.
    This is exactly how selection sort works!

    📶 Selection sort is a sorting algorithm where we repeatedly select the lowest value and move it to the sorted portion of the list.

Example:
    my_list = [8, 15, 4, 2]
    my_list = swap(my_list, 3, 0) # Swaps the values at indices 3 and 0
    print(my_list)                # Output: [2, 15, 4, 8]    
"""


# my solution
my_list = [8, 15, 4, 2]
print(f'Original List: {my_list}')

temp = min(my_list)

def swap(my_list, index1, index2):
  my_list[index1] = my_list[index2]
  my_list[index2] = temp

min_item_index = 0
for item in my_list:
  if item == min(my_list):
    min_item_index = my_list.index(item)
#for loop can be simplified to the following:
# min_item_index = my_list.index(min(my_list))

swap(my_list, min_item_index, 0)
print(f'Min Index: {min_item_index}\nMin Item: {temp}')
print(f'Swapped List: {my_list}')




# below is the official CodeDex solution
def swap(input_list, index_1, index_2):
  temp = input_list[index_1] # Using temp so we don't lose the original value at index_1
  input_list[index_1] = input_list[index_2]
  input_list[index_2] = temp
  return input_list # Make sure to return the swapped list

# The lowest index before we begin the for loop is 0

lowest_index = 0

# Step 2: Write the for loop that finds the lowest index in the list
# this keeps looping until the end of the list, and keeps updating my_list[lowest_index] in each iteration

for i in range(len(my_list)):
  if my_list[i] < my_list[lowest_index]:
    lowest_index = i

# Step 3: After finding the lowest index, use swap() to put the lowest value at the start of the list

my_list = swap(my_list, lowest_index, 0)
print(my_list)