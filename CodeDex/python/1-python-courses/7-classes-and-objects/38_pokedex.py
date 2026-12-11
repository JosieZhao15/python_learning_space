"""
Task

Since 1996, the Pokémon video game franchise has delighted players around the world with collectible pocket monsters. A Pokédex is a device that tracks the information for Pokémon that are seen or caught.

Create a new file called pokedex.py.

Next, let's define a Pokemon class with the following attributes:

entry (integer)
name (string)
types (list of strings)
description (string)
is_caught (boolean)
Note: Make sure to use the __init__() method.

Next, create an instance method called .speak() that prints a string of the sound a Pokémon makes. A Pokémon usually just says their name, so make the .speak() simply print out their name twice!

Then, create another instance method called .display_details() that prints the attributes of a Pokemon object like the following:

Entry Number: 25
Name: Pikachu
Type: Electric
Description: It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.
Pikachu has already been caught!

Lastly, create three Pokemon class objects and use the .speak() or .display_details() instance methods for each one.

For more information about any Pokémon you want to add, see the Pokédex!

Are you ready to earn the next badge?

Bonus: For all the super fans, try and add more attributes to the Pokemon class definition, like level, region, height, or weight.
"""

class Pokemon:

  def __init__(
    self,
    entry = int,
    name = str,
    types = list[str],
    description = str,
    is_caught = True
  ):
    self.entry = entry
    self.name = name
    self.types = types
    self.description = description
    self.is_caught = is_caught

  def speak(self):
    print(f'{self.name}, {self.name}!\n')
  
  def display_details(self):
    print(
      f'Entry Number: {self.entry}',
      f'Name: {self.name}',
      f'Type: {self.types}',
      f'Description: {self.description}\n\n',
      sep="\n"
      )

bulbasaur = Pokemon(
  1,
  'Bulbasaur',
  ['Grass', 'Poison'],
  'There is a plant seed on its back right from the day this Pokémon is born. The seed slowly grows larger.',
  True
  )

charmander = Pokemon(
  2,
  'Charmander',
  ['Fire'],
  'It has a preference for hot things. When it rains, steam is said to spout from the tip of its tail.',
  False
)

squirtle = Pokemon(
  3,
  'Squirtle',
  ['Water'],
  'When it retracts its long neck into its shell, it squirts out water with vigorous force.',
  True
)

bulbasaur.speak()
bulbasaur.display_details()

charmander.speak()
charmander.display_details()

squirtle.speak()
squirtle.display_details()