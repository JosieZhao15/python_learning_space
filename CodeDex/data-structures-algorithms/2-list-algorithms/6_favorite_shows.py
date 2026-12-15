"""
In this chapter, we will use lists to explore our first algorithms such as:

🔎 Linear search
🔎 Binary search
📶 Selection sort
"""

"""
Task Instructions:

Let's make a list of your all-time favorite TV shows! 📺

Create a list named favorite_shows with 3 shows inside.

Use indices to print each of the items in the list.

Use .append() or .insert() to add one more show to the list.

Print the length of the list using len().
"""

favorite_shows = [
    'show1',
    'show2',
    'show3'
]

print(favorite_shows[0])
print(favorite_shows[1])
print(favorite_shows[2])

favorite_shows.append('show4')
favorite_shows.insert(4, 'show5')

print(favorite_shows)
print(f'Length of the list: {len(favorite_shows)}')