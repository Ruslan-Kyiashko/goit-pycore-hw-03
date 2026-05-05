from datetime import datetime
def get_days_from_today(date):    #розраховує кількість днів між заданою датою date в форматі РРРР-ММ-ДД і поточною датою. Інформує про неправильний формат
    try:
        date = datetime.strptime(date, "%Y-%m-%d")
        difference = datetime.today() - date
        return difference.days
    except ValueError:
        return "Помилка: Неправильний формат дати. Використовуйте РРРР-ММ-ДД."
    
print (get_days_from_today("2026-02-01"))    #приклад розрахунку з минулою датою
#print (get_days_from_today("2027-02-01"))    #приклад розрахунку з майбутньою датою
#print (get_days_from_today("027-02-01"))     #приклад розрахунку з неправильним форматом року