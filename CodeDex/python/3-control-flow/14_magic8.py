#import random

#num = random.randint(1, 9)
#print(num)

import random

answer = [
  "Yes - definitely.",
  "It is decidedly so.",
  "Without a doubt.",
  "Reply hazy, try again.",
  "Ask again later.",
  "Better not tell you now.",
  "My sources say no.",
  "Outlook not so good.",
  "Very doubtful."
  ]

question = input('Question: ')
#print(question)

random_answer = random.choices(answer)[0]
print(f'Magic 8 Ball: {random_answer}')