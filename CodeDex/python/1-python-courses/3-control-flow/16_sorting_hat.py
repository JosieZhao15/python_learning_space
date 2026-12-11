"""
The Sorting Hat is a magical talking hat at Hogwarts School of Witchcraft and Wizardry. The hat decides which of the four "Houses" each first-year student goes to:

🦁 Gryffindor
🦅 Ravenclaw
🦡 Hufflepuff
🐍 Slytherin


Write a program that asks the user some questions with the int() and input() functions:

Q1) Do you like Dawn or Dusk?
    1) Dawn
    2) Dusk

If answer is equal to 1, Gryffindor and Ravenclaw both get a +1.
Else if answer is equal to 2, Hufflepuff and Slytherin both get a +1.
Else, output the message "Wrong input."
Q2) When I’m dead, I want people to remember me as:
    1) The Good
    2) The Great
    3) The Wise
    4) The Bold

If the answer is 1, Hufflepuff +2.
Else if answer is 2, Slytherin +2.
Else if answer is 3, Ravenclaw +2.
Else if answer is 4, Gryffindor +2.
Else, output the message "Wrong input."
Q3) Which kind of instrument most pleases your ear?
    1) The violin
    2) The trumpet
    3) The piano
    4) The drum

If the answer is 1, Slytherin +4.
Else if the answer is 2, Hufflepuff +4.
Else if the answer is 3, Ravenclaw +4.
Else if the answer is 4, Gryffindor +4.
Else, output "Wrong input."
Lastly, print out the score for each house.

Bonus: If you want to go further, see if you can figure out how to print out the house with the most points!
"""


print('Q1) Do you like Dawn or Dusk?')
print('1) Dawn')
print('2) Dusk')
question1 = int(input('enter your answer (1-2): '))

print('Q2) When I’m dead, I want people to remember me as:')
print('1) The Good')
print('2) The Great')
print('3) The Wise')
print('4) The Bold')
question2 = int(input('enter your answer (1-4): '))

print('Q3) Which kind of instrument most pleases your ear?')
print('1) The violin')
print('2) The trumpet')
print('3) The piano')
print('4) The drum')
question3 = int(input('enter your answer (1-4): '))

gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

#question1
if question1 == 1:
  gryffindor = gryffindor + 1
  ravenclaw = ravenclaw + 1
elif question1 == 2:
  hufflepuff = hufflepuff + 1
  slytherin = slytherin + 1
else:
  print('Wrong input')

#question2
if question2 == 1:
  hufflepuff = hufflepuff + 2
elif question2 == 2:
  slytherin = slytherin + 2
elif question2 == 3:
  ravenclaw = ravenclaw + 2
elif question2 == 4:
  gryffindor = gryffindor + 2
else:
  print('Wrong input')

#question3
if question3 == 1:
  slytherin = slytherin + 4
elif question3 == 2:
  hufflepuff = hufflepuff + 4
elif question3 == 3:
  ravenclaw = ravenclaw + 4
elif question3 == 4:
  gryffindor = gryffindor + 4
else:
  print('Wrong input')

#score for each house
print(f'🦁 Gryffindor: {gryffindor}')
print(f'🦅 Ravenclaw: {ravenclaw}')
print(f'🦡 Hufflepuff: {hufflepuff}')
print(f'🐍 Slytherin: {slytherin}')