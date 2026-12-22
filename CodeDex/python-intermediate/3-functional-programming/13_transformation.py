"""
Transformation:
    map() - passes 1 element at once to the function
    filter() - passes 1 element at once to the function
    reduce() - passes 2 elements at once to the function
""" 

"""map() code example"""
# map() applies the given function to each element in the data and returns a new list
def divide_by_2(x):
  return x / 2
halved_numbers = map(divide_by_2, [1, 2, 3, 4, 5])
print(list(halved_numbers))
# Output: [0.5, 1.0, 1.5, 2.0, 2.5]


"""filter() code example"""
def filter_even(x):
  return x % 2 == 0
even_numbers = filter(filter_even, [1, 2, 3, 4, 5])
print(list(even_numbers)) # Output: [2, 4]



"""reduce() code example"""
    # reduce() takes a collection of iterable data and combines its elements into a single value via a function
    # this requires module import: from functools import reduce
    # reduce(function, data, initial)

from functools import reduce
def multiply(x, y):
  return x * y
product = reduce(multiply, [1, 2, 3, 4, 5])
print(product) # Output: 120


"""
Task Instructions:
    1 - First, use the filter() function to pick out the songs that are longer than 5 minutes (i.e., 5.00).
    2 - Next, use map() to convert all the durations of the songs in your playlist from minutes to seconds.
    3 - Lastly, add up the total playtime of the playlist with reduce().

    Since map(), filter(), and reduce() all use function parameters, it may be helpful to define 
    separate named functions for them:
        - A longer_than_five_minutes() function for filter().
        - A minutes_to_seconds() function for map().
        - An add_durations() function for reduce().
"""

from functools import reduce

# List of songs with their durations (in minutes)
playlist = [
  ('What Was I Made For?', 3.42), 
  ('Just Like That', 5.05), 
  ('Song 3', 6.55), 
  ('Leave The Door Open', 4.02), 
  ('I Can\'t Breath', 4.47), 
  ('Bad Guy', 3.14)
]

def longer_than_five_minutes(songlist):
   title, duration = songlist
   return duration > 5.00

def minutes_to_seconds(songlist):
    title, duration = songlist
    return (title, duration * 60)

def add_durations(total, songlist): 
    # total is the initial value to do the sum calculation, 0 is passed to total from reduce()
    # without the initial value 0, whatever first value is from the tuple is passed to total
    title, duration = songlist
    duration_seconds = duration * 60
    return round(total + duration_seconds)

long_songs = list(filter(longer_than_five_minutes, playlist))
print(f'Songs longer than 5 minutes: {long_songs}')

min_to_sec_songs = list(map(minutes_to_seconds, playlist))
print(f'Songs with durations in seconds: {min_to_sec_songs}')

sum_song_duration = reduce(add_durations, playlist, 0)
print(f'Total playtime of the playlist: {sum_song_duration} seconds')