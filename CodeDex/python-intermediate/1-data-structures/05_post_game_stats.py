"""
Task Instructions:
    Create a list of dictionaries where each dictionary represents a player. Include attributes such as 'name,' 'position,'
    and 'jersey number.'
    Print out a list of all player positions in the dataset.
    Choose a player and update their game statistics in the dataset.
    Calculate the average statistics (e.g., yards gained, touchdowns) for all players and print the results.
"""

import datetime

player1 = {
    'name': 'Shohei Ohtani',
    'position': 'Designated Hitter / Pitcher',
    'birthday': datetime.date(1994, 7, 5),
    'stats': {'yards_gained': 0, 'touchdowns': 0},
}

player2 = {
    'name': 'LeBron James',
    'position': 'Small Forward',
    'birthday': datetime.date(1984, 12, 30),
    'stats': {'yards_gained': 0, 'touchdowns': 0},
}

player3 = {
    'name': 'Lionel Messi',
    'position': 'Forward',
    'birthday': datetime.date(1987, 6, 24),
    'stats': {'yards_gained': 0, 'touchdowns': 0},
}

player4 = {
    'name': 'Serena Williams',
    'position': 'Singles Player',
    'birthday': datetime.date(1981, 9, 26),
    'stats': {'yards_gained': 0, 'touchdowns': 0},
}

player5 = {
    'name': 'Patrick Mahomes',
    'position': 'Quarterback',
    'birthday': datetime.date(1995, 9, 17),
    'stats': {'yards_gained': 312, 'touchdowns': 3},
}

players = [player1, player2, player3, player4, player5]

# print all positions
positions = [player['position'] for player in players]
print('Positions:', positions)

# update a player's stat
player3['stats'].update({'yards_gained': 100, 'touchdowns': 10})
print(player3)

# calculate the average statistics
stats = [player['stats'] for player in players]

yards_gained = [stat['yards_gained'] for stat in stats]
avg_yards_gained = sum(yards_gained) / len(yards_gained)
print(avg_yards_gained)

touchdowns = [stat['touchdowns'] for stat in stats]
avg_touchdowns = sum(touchdowns) / len(touchdowns)
print(avg_touchdowns)
