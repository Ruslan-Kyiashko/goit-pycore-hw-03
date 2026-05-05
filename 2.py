import random
def get_numbers_ticket (min, max, quantity):
    lottery_numbers = []                                #створюємо порожній список
    counter = 0                                         #створюємо змінну для підрахунку кількості чисел в списку
    if 1 <= min <= quantity <= 1000 and max <= 1000:    #перевіряємо вхідні параметри на відповідність заданим обмеженням
        while counter < quantity:                       #цикл працює, поки в множині не набереться потрібна кількість чисел
            lottery_numbers.append (random.randint (min,max))   #наповнюємо список згенерованими числами
            lottery_numbers = list(set(lottery_numbers))        #прибираємо зі списку можливі дублі чисел
            counter = len(lottery_numbers)              #рахуємо наявну кількість чисел в списку
    lottery_numbers.sort()                              #сортуємо числа в списку
    return lottery_numbers
print (get_numbers_ticket(1,5,3))          #приклад набору унікальних випадкових чисел для таких лотерей з великою вірогідністю повторів
print (get_numbers_ticket(0,1005,1006))    #приклад1 набору змінних, які не відповідають умові лотереї
print (get_numbers_ticket(10,30,6))        #приклад2 набору змінних, які не відповідають умові лотереї