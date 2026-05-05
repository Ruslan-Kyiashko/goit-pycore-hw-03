from datetime import datetime, timedelta, date
users = [
    {"name": "John Doe", "birthday": "1985.05.08"},     #др на цьому тижні
    {"name": "Jane Smith", "birthday": "1990.05.09"},   #др в суботу на цьому тижні
    {"name": "Doe Smith", "birthday": "1990.01.02"}     #др в наступному році
]

def get_upcoming_birthdays (users):
    today = datetime.today().date()
    #today = date(2026, 12, 31)      #Для тесту списку в кінці року
    today_year = today.year
    upcoming_birthdays=[]
    for user in users:
        birth_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        congratulation_date = birth_date.replace (year = today_year)
        difference = congratulation_date - today
        if congratulation_date < today:
            congratulation_date = congratulation_date.replace (year = today_year + 1)
            difference = congratulation_date - today
        if 0 <= difference.days < 7:
            #print(difference.days)
            #print(congratulation_date.weekday)
            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            if congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)
            #print(user["name"])
            upcoming_birthdays.append({"name":user["name"],"congratulation_date":congratulation_date.strftime("%Y.%m.%d")})
            #print(congratulation_date)
    return upcoming_birthdays
upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)

        