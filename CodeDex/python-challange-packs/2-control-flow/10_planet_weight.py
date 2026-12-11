"""
Task Instructions
The year is 2199... Humanity is now an interplanetary species, freely traveling across the solar system! 🚀

Create a weight conversion program that:

Asks the user for their Earth weight (as a float).
Asks the user for a planet number (as an int).
Then, use an if/elif/else statement to calculate the user's weight on the destination planet.

To calculate the user's weight:

destination weight=Earth weight × relative gravity
Number	Planet	Relative Gravity
1	Mercury	0.38
2	Venus	0.91
3	Mars	0.38
4	Jupiter	2.53
5	Saturn	1.07
6	Uranus	0.89
7	Neptune	1.14
If the user enters a planet number outside of 1 - 7, print a message that says 'Invalid number'.
"""


earth_weight = float(input('1) What is your Earth weight? '))
#print(earth_weight)

question2 = """2) What planet you are going?
1 Mercury
2 Venus
3 Mars
4 Jupiter
5 Saturn
6 Uranus
7 Neptune"""
print(question2)
planet_number = int(input('Enter the planet number: '))
#print(planet_number)

#Relative Gravity
mercury = 0.38
venus = 0.91
mars = 0.38
jupiter = 2.53
saturn = 1.07
uranus = 0.89
neptune = 1.14

if planet_number == 1:
  destination_weight = mercury * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 2:
  destination_weight = venus * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 3:
  destination_weight = mars * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 4:
  destination_weight = jupiter * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 5:
  destination_weight = saturn * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 6:
  destination_weight = uranus * earth_weight
  print(f'Your destination weight is: {destination_weight}')
elif planet_number == 7:
  destination_weight = neptune * earth_weight
  print(f'Your destination weight is: {destination_weight}')
else:
  print('Invalid number')