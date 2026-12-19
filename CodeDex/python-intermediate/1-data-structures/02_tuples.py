"""
Tuples:
    Tuples are ordered collections that cannot be changed after creation.
    Tuples are immutable. Their values can't be changes.
    Tuples are created using (), for example:
        person = ('Kat', 24)
        navy_blue = (0, 0, 128)

Using Tuples:
    Access specific elements in a Tuple:
        full_name = ('Ada', 'Lovelace')
        first_name = full_name[0]
        print(first_name) # Output: Ada

    Tuples can also be combined:
        # Combining tuples
        t1 = 'a',
        t2 = 'b',
        t3 = t1 + t2

        print(t3)  # Output: ('a', 'b')

List Comprehension:
    new_list = [expression for item in iterable if condition]

"""


"""
Task Instructions:
    Let's use latitude and longitude to create tuples of our friends locations!

    Create a tuple for the city you are in.
    Create 3 tuples for your friends, each with the latitude and longitude of their cities.
    Print the locations of all your friends.
    Which of your friends is the furthest away?

    Bonus: See if you can combine all the tuples into one tuple.
"""

# my solution
people = (
    ("Alice", 37.7749, -122.4194, "San Francisco"),
    ("Bob", 40.7128, -74.0060, "New York"),
    ("Chloe", 36.0679, 120.3826, "Qingdao"),
    ("David", 31.2304, 121.4737, "Shanghai"),
    ("Elena", 35.6762, 139.6503, "Tokyo"),
)

# Accessing Tuple using for loop:
for _,_,_,city in people:
    print(city)

# Accessing Tuple using a list:
cities = [people[3] for people in people]
print(cities)


# Codédex solution:
friend1_location = (37.7749, -122.4194)   # San Francisco
friend2_location = (40.7128, -74.0060)    # New York
friend3_location = (4.624335, -74.063644) # Bogota

# Bonus: Accessing Tuple Elements
print("Latitude and Longitude of the furthest friend's location:", friend1_location)

all_friends_locations = friend1_location + friend2_location + friend3_location

print("All friends' locations combined:", all_friends_locations)