"""
What are Data Structures:
    Data structures are fundamental concepts in computer science that define how data is stored, organized, and manipulated efficiently. 🔢
    Let’s take a look at three data structures that are built in Python by default!

1) Lists:
    Lists store items in a specific order, allowing you to add, remove, and access items by their position (index).
    A list can be created using square brackets [ ], with items separated by commas.

    cafe_menu = ['Coffee', 'Espresso', 'Cappuccino', 'Latte', 'Tea']
    breakfast_menu = ['Coffee Cake', 'Cinnamon Roll', 'Bagel']
    cafe_menu.append('Bubble Tea')  # Adds Bubble Tea to the list
    print(cafe_menu[2])             # Output: Cappuccino

    
2) Dictionaries:
    Dictionaries store key:value pairs, making it easy to look up values by their associated key.
    It can be created using curly brackets { }, with pairs separated by commas.

    # single value dictionary
    book = {
    'title': 'The Song of Achilles',
    'author': 'Madeline Miller',
    'genre': 'Historical Fiction',
    'year': 2011
    }
    print(book['title'])            # Output: The Song of Achilles

    # multi value dictionary
    personas = {
    "maya": ["hiking", "indie music", "iced matcha"],
    "leo": ["sci-fi movies", "cooking"]
    }

    
3) Sets:
    Sets store unique values in an unordered collection. You can quickly check if an item is in the set and add new items, but there are no duplicates.
    It can be created using curly brackets { }, with items separated by commas.

    fruits = {'🍎 apple', '🍌 banana', '🍒 cherry'}
    fruits.add('🍊 orange')         # Adds orange to the set
    print('🍎 apple' in fruits)     # Output: True

"""


"""
Task Instructions
Let's find some data from real life and bring them into the digital world:

Create a list named friends with your friends’ names.
Create a dictionary named song with info on the tune you're playing on repeat:
    - name
    - artist
    - year
Create a set named places of some cities you want to visit.
Print out all three to make sure it worked.
"""


# list
friends = [
  'Jenny',
  'Howie',
  'Allen',
  'Jack',
  'Alice'
]

# dictionary
song = {
  'name': [
    'Choosin\' Texas',
    'Man I Need',
    'Smells Like Teen Spirit',
    'Billie Jean'
    ],
  'artist': [
    'Ella Langley',
    'Olivia Dean',
    'Nirvana',
    'Michael Jackson'
    ],
  'year': [
    2026,
    2026,
    1991,
    1983
    ]
}

# set
places = {
  'London',
  'Cusco',
  'Tokyo'
}


print(friends)
print(song)
print(places)