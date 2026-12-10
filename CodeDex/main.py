import datetime, bday_messages

today = datetime.date.today()
next_birthday = datetime.date(2027, 8, 6)
days_away = (next_birthday - today).days

def bday_calculator():
    if today == next_birthday:
        print(bday_messages)
    else:
        print(f'The next birthday is {days_away} days away.')

bday_calculator()
