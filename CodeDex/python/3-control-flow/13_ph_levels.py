#import random

#ph = random.randint(0, 14)

"""
Often inside conditions, we are comparing two values. To do so, we need to use a different type of operator called a relational operator that compares values:

== equal to
!= not equal to
> greater than
< less than
>= greater than or equal to
<= less than or equal to
"""

ph = int(input('Enter a pH value between 0 and 14: '))

if ph > 7:
  print('Basic')
elif ph < 7:
  print('Acidic')
else:
  print('Neutral')