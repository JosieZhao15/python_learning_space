"""
Create a terminal_game.py that walks the player through a captivating mini-game adventure! In each step of the adventure, the player should be presented with 2 or more options on where to go next.

Be as creative as you want with this, but make sure your code runs!

Some ideas include:

A space-based adventure of a crew of curious individuals exploring an unknown galaxy.
A “Day in the Life” story that walks you through choices the main character makes based on conditions like the time of day, the actions that the player take, etc.
A classic mini-RPG (role-playing game) with hp health points, character moves like attack/block/heal, and NPCs (non-player characters) that attacks based on a random number generator.
"""


print('🌌👾'*4)
print('Space Adventures')
print('🌌👾'*4)

print("""
1) Which planet would you like to explore?
  1.Mars
  2.Venus""")
answer1 = int(input('Enter your answer: '))

if answer1 == 1:
  print("""
2) How long do you want to stay here?
   1. One year
   2. Two years
   3. Three years""")
  answer2 = int(input('Enter your answer: '))
  while answer2 == 1 or answer2 == 2:
    answer2 = int(input('Choose again: '))
  print('You got it!')
elif answer1 == 2:
  print('You got it!')