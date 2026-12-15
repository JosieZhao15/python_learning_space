"""
Binary Search:
    - Binary search is an efficient algorithm for finding an item in a sorted list. It works by repeatedly dividing the search in half until the item is found (or not).
    - To remember this, “binary” means two (divide everything into two halves). 💡
    - And binary search is a classic "divide and conquer" algorithm
"""

"""
Task Instructions:
    We've implemented some of binary search for you already. Your job is to finish it:

    If the value at the middle of the input list is the target value, return True.
    If the target is larger than the middle value of the list, return the value of binary search of the right half of the list.
    The second bullet point is the trickier portion to implement, and it will involve a recursive call to binary search.
    If you need help, take a look at the recursive call that we've given you. We've written the portion of the algorithm where
    we make a recursive call of the left half of the list
"""

def binary_search(input_list, target):
    if not input_list:
         return False
  
    mid = len(input_list) // 2

    if input_list[mid] == target:
         return True
    elif target < input_list[mid]: # in python, relational operator still works with string elements
         return binary_search(input_list[:mid-1], target)
    elif target > input_list[mid]:
         return binary_search(input_list[mid+1:], target)

email_list = [
  'dwight.schrute@dundermifflin.com', 
  'michael.scott@dundermifflin.com',
  'mgoodyear@lumonindustries.com',
  'walter.white@jpwynnehigh.edu',
  'hank@dea.gov',
  'kimberly.finkle@essexu.edu',
  'sheldon@caltech.edu',
  'elliot@allsafe.com',
  'mr.robot@fsociety.com',
  'mulder@fbi.gov',
  'carrie@sexandthecity.tvs',
  'pleasecallmebarney@yahoo.com',
  'buffy@sunnydale.edu'
]

print(binary_search(email_list, 'mgoodyear@lumonindustries.com'))
print(binary_search(email_list, 'mark.scout@lumonindustries.com'))

empty_list = []
print(binary_search(empty_list, 'dwight@dundermifflin.com')) 