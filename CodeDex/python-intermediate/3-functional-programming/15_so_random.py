"""
Task Instructions:
    1) make a function capitalize_suffix() to make the suffixes list with capitalized string elements
        and use the map() function to apply it to suffixes
    2) use list comprehensions to generate 10 fantasy names, using create_fantasy_name().
        Save to a new random_names list.
    3) make function fire_in_name(name) that returns True if 'Fire' is in name.
    4) make function concatenate_names(name1, name2) that returns a string of name1 + name2.
    5) Use filter() and apply fire_in_name() to the random_names list.
    6) Use reduce() and apply concatenate_names() to the filtered names.
    7) Lastly, define one more function, display_name_info(), that does the following:
            - Prints the generated fantasy names with a for loop.
            - Prints the filtered names that include 'Fire'.
            - Prints the reduced names.
"""

import random
from functools import reduce

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

def capitalize_suffix(names):
    return names.capitalize()




# task 1
capitalized_suffixes = list(map(capitalize_suffix, suffixes))




# task 2
def create_fantasy_name(list_1, list_2):
   random_names = [random.choice(list_1) + ' ' + random.choice(list_2) for i in range(10)]
   return random_names

random_names = create_fantasy_name(prefixes, capitalized_suffixes)
print(f'\nRandom Names: {random_names}')




# task 3
# task 3, solution 1 - prints bool for every element in list:
def fire_in_name1(names, target):
    return [target in name for name in names]

match = fire_in_name1(random_names, 'Fire')
print(f'\nFire in Names True/False: {match}')

# task 3, solution 2
# prints only one bool for all element, as long as one name contains target the bool is True
def fire_in_name2(names, target):
    for name in names:
        if target in name:
            return True
    return False

match_all = fire_in_name2(random_names, 'Fire')
print(f'\nFire in Names All Trues/Falses: {match_all}')




# task 4
def concatenate_names1(name1, name2):
    concat_list = []
    for i in range(len(name1)):
        concat_name = name1[i] + ' ' + name2[i]
        concat_list.append(concat_name)
    return concat_list

concat_name_list = concatenate_names1(prefixes, capitalized_suffixes)
print(f'\nConcatenated Names: {concat_name_list}')




# task 5
def fire_in_name3(names):
    return 'Fire' in names

filtered_names = list(filter(fire_in_name3, random_names))
print(f'\nFiltered Random Names that Contain "Fire": {filtered_names}')




# task 6
def concatenate_names2(initial, names):
    return initial + (' ' if initial else '') + names 
    #this line checks if initial is empty, if it is, removes the space between words, it's doing the same things as if else statement below
"""
    space = ''
    if initial == '':
        space = ''
    else:
        space = ' '
    return initial + space + names
"""

concat_name_list2 = reduce(concatenate_names2, filtered_names, '')
print(f'\nReduced Names: {concat_name_list2}')




# task 7
def display_name_info():
    for name in random_names:
        print(name)
    print(filtered_names)
    print(concat_name_list2)

display_name_info()

