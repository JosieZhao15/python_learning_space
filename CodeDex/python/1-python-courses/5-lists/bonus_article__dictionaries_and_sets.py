"""
Dictionaries & Sets in Python
We've already learned about Python lists, which allow us to store and access a bunch of items in order.

They are awesome and super useful, but Python has more data structures! Sometimes, you need something faster to search, smarter to organize, or better at finding exactly what you need.

That’s where dictionaries and sets come in. 📦

# Dictionaries
Imagine you’re storing friends’ phone numbers like this:

friends = ['Taylor', 'Xin Xin', 'Hans']
numbers = ['626-342-1072', '614-555-5678', '614-555-9999']

This works... but it's annoying. The values are stored in two separate lists and you have to match indices just to find one phone number. 😩

Dictionaries solve this.

Dictionaries connect a key to a value. They are ordered collections that store data as key:value pairs.

dictionary = {
  key1: value1,
  key2: value2,
  key3: value3
}

So for example:

contacts = {
  'Taylor': '626-242-1072',
  'Xin Xin': '614-555-5678',
  'Hans': '614-555-9999'
}

The key is unique (like your friend's name), and value is whatever info you want (like their phone number).

This pairing allows for very efficient retrieval of data.

# Accessing Values
With lists, we access their items by index. But with dictionaries, we access their items by key. 🔑

To access the value associated with a specific key in a dictionary, we use [ ] brackets with the key inside.

Now, instead of guessing positions, we can find Xin Xin's phone number by:

print(contacts['Xin Xin'])  
# Output: 614-555-5678

Boom. Direct lookup. ⚡

Key ideas to remember (pun intended):

Each key must be unique.
Each key maps to a value (anything you need!).
Keys are immutable and cannot change after creation.
## Dictionary Methods
Dictionaries come equipped with various methods to streamline common tasks. These include:

.keys() returns just the keys from a dictionary.
.values() returns just the values.
.items() returns a list of the key:value pairs as tuples (another type of data structure haha).
print(contacts.keys())
# Output: dict_keys(['Taylor', 'Xin Xin', 'Hans'])

print(contacts.values())
# Output: dict_values(['626-242-1072', '614-555-5678', '614-555-9999'])

print(contacts.items())
# Output: dict_items([('Taylor', '626-242-1072'), ('Xin Xin', '614-555-5678'), ('Hans', '614-555-9999')])

# Sets
Lists are awesome for keeping order, but sometimes you don't care about order and just want unique items (no duplicates), and fast. Sets are perfect for that.

Sets are unordered collections of unique items with no duplicates.

Unlike lists or tuples, sets do not have an order, making them perfect for scenarios where the sequence of the elements is not important. They also automatically remove duplicates.

Sets are useful when dealing with unique elements and performing tasks such as:

Working with a database of user profiles, each with a unique ID.
Looking up only information with a unique tag attached to it.
Searching for something and filtering out the results by category.
Comparing two sets for the same values.
This makes sets great for finding unique items or eliminating duplicates.

We can create a set using curly braces { }. Each set item is separated by a comma:

set_example = {value1, value2, value3}

So for example, if we want store things that our cats (Mochi and Cloud) like:

mochi_favorites = {'Tuna', 'Chestnuts', 'Corn', 'Valerian Root Tea', 'Catnip'}
cloud_favorites = {'Salmon', 'Chicken', 'Catnip', 'Sweet Potato', 'Rice'}

The mochi_favorites set contains five items, in no particular order.

Note: Dictionaries and sets can be made with curly braces but sets do not use key:value pairs.

# Set()
One thing to watch out for: empty sets! ⚠️ This is a classic beginner mistake:

bean_favorites = {}

This actually creates a dictionary, not a set.

So to make an empty set, we can use the set() constructor:

bean_favorites = set()

## Set Methods
Sets support various methods that allow us to combine sets, find common items, or filter out items. This makes sets powerful for data manipulation.

There are three methods in particular:

.union(): Combines two or more sets and returns a new set.
.intersection(): Returns a set of items common to two or more sets.
.difference(): Returns a set of items found only in the calling set.
print(mochi_favorites.union(cloud_favorites))
# Output: {'Tuna', 'Chestnuts', 'Corn', 'Valerian Root Tea', 'Catnip', 'Salmon', 'Chicken', 'Sweet Potato', 'Rice'}

print(mochi_favorites.intersection(cloud_favorites))
# Output: {'Catnip'}

print(mochi_favorites.difference(cloud_favorites))
# Output: {'Tuna', 'Chestnuts', 'Corn', 'Valerian Root Tea'}

# When to Use What
Now, you have three data structures to choose from when storing things!

Each has its own advantages, so to go over it one more time:

Data Structure	When to use it	Example
List	Ordered items	Grocery list 🛒
Dictionary	Key → value lookups	Friends’ contact 📱
Set	Unique items, fast checks	Cats' favorite food 😼
Go put them to work. 🐍✨
"""