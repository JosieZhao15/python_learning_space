"""
Task

Create a drive_thru.py program with your favorite fast food chain's menu.
Define a get_item() function that takes in one parameter, the number of the item you want to order, and returns the name of that item!

For example, if you called the function with:
    Argument value 1, it could return '🍔 Cheeseburger'.
    Argument value 2, it could return '🍟 Fries'.
    Argument value 3, it could return '🥤 Soda'.
    Argument value 4, it could return '🍦 Ice Cream'.
    Argument value 5, it could return '🍪 Cookie'.
Make sure to call this function a few times to make sure that it works!

Lastly, let's do the following:
    Create a welcome menu and put that in a welcome() function.
    Create a main program that takes in user input with input().
"""

print('Welcome Menu:')
print("""
1. 🍔 Cheeseburger
2. 🍟 Fries
3. 🥤 Soda
4. 🍦 Ice Cream
5. 🍪 Cookie
""")

menu = [
  '🍔 Cheeseburger',
  '🍟 Fries',
  '🥤 Soda',
  '🍦 Ice Cream',
  '🍪 Cookie'
]

def get_item(item_number):
  return menu[item_number]

import random
random_generated_menu_pick = random.randint(0, len(menu)-1)
print('Random Generated Menu Item Pick: ' + get_item(random_generated_menu_pick))

user_input_menu_pick = int(input('Enter your menu item number: ')) - 1

def welcome():
  return menu[user_input_menu_pick]

print('User Menu Pick: ' + welcome())