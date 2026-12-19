"""
Dictionaries:
    # Creating a dictionary
    student_info = {'name': 'Alice', 'age': 9, 'grade': 'A'}

    # Accessing dictionary elements
    print('Name:', student_info['name'])
    print('Age:', student_info['age'])
    print('Grade:', student_info['grade'])

    # Modifying dictionary elements
    student_info['age'] = 10
    print('Updated Age:', student_info['age'])


Task Instructions:
    As one of the cultural capitals of the world, NYC is the home of the Met Museum. 🏛️
    It has one of the biggest art collections in the world!
    Let’s catalog an artifact from the museum! 🖼️ 👩‍🎨
    First, search the Met Museum site for your favorite artifact. Scroll to "Artwork Details" and let's start cataloging.
    On the Python editor, create a dictionary with the information of your artifact, including:
        artist
        period
        date
    Lastly, print the dictionary. What do you see? What if we just want to print the keys, or the values?
"""

import datetime

artifact = {
    'artist': ['name1', 'name2', 'name3'],
    'period': ['1800s', '1900s', '1700s'],
    'date': [datetime.date(2026, 12, 19), datetime.date(2020, 1, 24), datetime.date(2000, 4, 6)]
}

print(artifact)
print(artifact['period'])
print(artifact.keys())
print(artifact.values())

