# while loop
# unlimited number of loop repetitions, it continues as long as the condition is True

print('BANK OF CODÉDEX')

pin = int(input('Enter your pin: '))

while pin != 1234:
  pin = (int(input('Incorrect PIN. Enter your PIN again: ')))
print('PIN accepted!')