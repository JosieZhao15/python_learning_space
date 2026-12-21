"""
HIgher Order Functions:
     higher-order functions can take other functions as arguments or return functions as results.
     this is like a nested function, define first function, then define second function, and
     use the second function as an input for the first function, see example below:
"""

# Define the Higher-order function 
def apply_operation(operation, numbers):
  result = []
  for num in numbers:
    result.append(operation(num))
  return result

# Example operation
def double(x):
  return x * 2

# List of numbers
numbers_list = [1, 2, 3, 4, 5]

# Using the higher-order function
doubled_numbers = apply_operation(double, numbers_list)

# Displaying the outcomes
print('Original Numbers:', numbers_list)
print('Doubled Numbers:', doubled_numbers)


"""
Task Instructions:
    1 - First, define a translator() function that takes a single language parameter.
    2 - Inside the function, add a translations dictionary that contains translations
        for common phrases in different languages:
            translations = {
                'spanish': {'hello': 'hola', 'goodbye': 'adiós', 'thank you': 'gracias'},
                'french': {'hello': 'bonjour', 'goodbye': 'au revoir', 'thank you': 'merci'},
                'italian': {'hello': 'ciao', 'goodbye': 'arrivederci', 'thank you': 'grazie'}
            }
    3 - Next, define an inner translate_word() function that takes a word parameter and
        returns a translation if the word exists in a specific language.
    4 - Return the inner translate_word() function from the outer translator() function.
    5 - Finally, let's test our translator() function with different languages:
            translate_to_spanish = translator('spanish')
            print(translate_to_spanish('hello')) # Output: hola
"""

import random

def translator(language: str):
   translations = {
     'spanish': {'hello': 'hola', 'goodbye': 'adiós', 'thank you': 'gracias'},
     'french': {'hello': 'bonjour', 'goodbye': 'au revoir', 'thank you': 'merci'},
     'italian': {'hello': 'ciao', 'goodbye': 'arrivederci', 'thank you': 'grazie'}
   }

   language_lower = language.strip().lower()
   language_pick = translations.get(language_lower)

   def translate_word(word: str):
        if language_pick is None:
           return f'{language} doesn\'t exist in the translation dictionary.'
        word_lower = word.strip().lower()
        return language_pick.get(word_lower, f'{word} doesn\'t exist')

   return translate_word

languages = ['Spanish', 'French', 'Italian', 'Japanese', 'Korean']
languages_index = random.randint(0, (len(languages)-1))
language = languages[languages_index]

words = ['Hello', 'Goodbye', 'Thank You']
words_index = random.randint(0, (len(words)-1))
word = words[words_index]

print(f'Translate to: {language}')
translate_to_language = translator(language)
print(f'Word to translate: {word}')
print(f'Word translated to {language}: {translate_to_language(word)}')