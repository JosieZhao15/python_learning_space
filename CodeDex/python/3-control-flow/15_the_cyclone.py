height = int(input('How tall are you in cm? '))
credit = int(input('How many credits do you have? '))

if height >= 137 and credit >= 10:
  print('Enjoy the ride!')
elif height < 137 and credit >= 10:
  print('You are not tall enough to ride.')
elif height >= 137 and credit < 10:
  print('You don\'t have enough credits.')
else:
  print('You are not tall enough and don\'t have enough credits to ride')