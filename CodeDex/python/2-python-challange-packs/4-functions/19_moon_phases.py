"""
Task Instructions
Why are there so many Moon emojis? Each one represents a different Moon phase, the shape of the Moon's sunlit portion as viewed from the Earth.

Write a moon_phase() function that takes in a phase parameter of the Moon phase name given below and returns the correct Moon emoji for it:

New Moon → 🌑
Waxing Crescent → 🌒
First Quarter → 🌓
Waxing Gibbous → 🌔
Full Moon → 🌕
Waning Gibbous → 🌖
Last Quarter → 🌗
Waning Crescent → 🌘
Else an invalid phase name is passed to moon_phase(), return 'Invalid moon phase'.

Call the moon_phase() to test it out:

answer = moon_phase('New Moon')
print(answer)  

# Output: 🌑
"""


print('Moon Phases:')
print("""
1) New Moon 🌑
2) Waxing Crescent 🌒
3) First Quarter 🌓
4) Waxing Gibbous 🌔
5) Full Moon 🌕
6) Waning Gibbous 🌖
7) Last Quarter 🌗
8) Waning Crescent 🌘
""")

moon_phase_icons = [
  '1) New Moon 🌑',
  '2) Waxing Crescent 🌒',
  '3) First Quarter 🌓',
  '4) Waxing Gibbous 🌔',
  '5) Full Moon 🌕',
  '6) Waning Gibbous 🌖',
  '7) Last Quarter 🌗',
  '8) Waning Crescent 🌘'
]


# using while loop
def moon_phase():
  moon_phase_index = int(input('Enter your moon phase: ')) - 1
  max_index = len(moon_phase_icons) - 1 # max is 7

  while (moon_phase_index > max_index) or (moon_phase_index < 0):
    print('Invalid Number')
    moon_phase_index = (int(input('Enter your moon phase: ')) - 1)
  
  print(moon_phase_icons[moon_phase_index])

moon_phase()


# using for loop
def moon_phase2():
  moon_phase_index = int(input('Enter your moon phase: ')) - 1
  max_index = len(moon_phase_icons) - 1 # max is 7

  for repetition in range(10):
    if (moon_phase_index > max_index) or (moon_phase_index < 0):
      print('Invalid Number')
      moon_phase_index = (int(input('Enter your moon phase: ')) - 1)
    else:
      break
  else:
    print("Too many invalid attempts.")
    return # Indented inside `else:` so it exits before `print(...)`
  
  print(moon_phase_icons[moon_phase_index])

moon_phase2()