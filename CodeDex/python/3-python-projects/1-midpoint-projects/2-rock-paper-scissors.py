"""
Create a program where the user plays a round of Rock, Paper, Scissors against the computer.

The rules are as follows:

Rock beats Scissors.
Scissors beat Paper.
Paper beats Rock.
First, create a player and a computer variable.

Prompt the player to select number between 1 and 3 with input() and store it in player:

1 is for '✊' (Rock).
2 is for '✋' (Paper).
3 is for '✌️' (Scissors).
Then, use the random.randint() method to assign a number to the computer variable (1 to 3).

Lastly, use control flow to compare the user's choice and the computer's choice, determine the winner, and print out who won.

The output should look something like this:

===================
Rock Paper Scissors
===================

1) ✊
2) ✋
3) ✌️
Pick a number: 2

You chose: ✋
CPU chose: ✊
The player won!
"""


import random

computer = random.randint(1,3)

print("""===================
Rock Paper Scissors
===================

1) ✊
2) ✋
3) ✌️
""")
player = int(input('Pick a number: '))

if player == 1:
  print(f'You chose: ✊')
elif player == 2:
  print(f'You chose: ✋')
elif player == 3:
  print(f'You chose: ✌️')
else:
  print('Incorrect input.')

if computer == 1:
  print(f'CPU chose: ✊')
elif computer == 2:
  print(f'CPU chose: ✋')
else:
  print(f'CPU chose: ✌️')

#player picks 1
if player == 1 and computer == 1:
  print('It\'s a tie!')
elif player == 1 and computer == 2:
  print('The CPU won!')
elif player == 1 and computer == 3:
  print('The player won!')

#player picks 2
elif player == 2 and computer == 1:
  print('The player won!')
elif player == 2 and computer == 2:
  print('It\'s a tie!')
elif player == 2 and computer == 3:
  print('The CPU won!')

#player picks 3
elif player == 3 and computer == 1:
  print('The CPU won!')
elif player == 3 and computer == 2:
  print('The player won!')
elif player == 3 and computer == 3:
  print('It\'s a tie!')