"""
Index:
An index is an item's position in a list. Python is 0-indexed, meaning that the indices starts at 0

Negative Index:
Another thing to note about index is that it can be positive or negative.
If the index is negative, it starts from -1 (which is the last item of a list) and it goes backwards from there.

Slicing:
Is there a way to get more than just one individual item? Yep! It's called slicing.
Slicing is where we can access certain parts of a sequence.
Instead of accessing an item using a single index like name[index], we can get multiple items by specifying where to start and where to end the range like name[start : end].

IndexError:
There is a common error in Python when dealing with sequences called the IndexError. This is what happens when the index is out of the range of a list.
"""

"""
Task

Create a todo.py program that will define a todo list that contains the following items:

'🏦 Get quarters.'
'🧺 Do laundry.'
'🌳 Take a walk.'
'💈 Get a haircut.'
'🍵 Make some tea.'
'💻 Complete Lists chapter.'
'💖 Call mom.'
'📺 Watch My Hero Academia.'
Print the first item and print the second item. What did you get?

Next, use slicing to print the third, fourth, and fifth items.

Try printing out the item at index 9 to see the IndexError before moving on.
"""

todo = ['🏦 Get quarters.', '🧺 Do laundry.', '🌳 Take a walk.', '💈 Get a haircut.', '🍵 Make some tea.', '💻 Complete Lists chapter.', '💖 Call mom.', '📺 Watch My Hero Academia.']

print(todo[0])
print(todo[2:5])
#print(todo[9])