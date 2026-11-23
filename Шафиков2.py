#Практическая 2
#1.
employed = True
vacation = False


alarm = employed and not vacation
print(alarm)

#2
def calc(operation: str, value_1: int, value_2: int):
    if operation == '+':
        return value_1 + value_2
    elif operation == '-':
        return value_1 - value_2
    elif operation == '*':
        return value_1 * value_2
    elif operation == '/':
        if value_2 != 0:
            return value_1 // value_2
        else:
            return "Ошибка: деление на ноль"
    else:
        return "Неизвестная операция"


print(calc('+', 4, 7))   # 11
print(calc('-', 15, 18)) # -3
print(calc('*', 5, 5))   # 25
print(calc('/', 49, 7))   # 7

#3
def sum(a: int, b: int) -> int:
    start = min(a, b)
    end = max(a, b)

    total_sum = 0
    for num in range(start, end + 1):
        total_sum += num
    return total_sum


print(sum(1, 10))

#4
month = int(input("Введите номер месяца (1-12): "))

if month < 1 or month > 12:
    print("Ошибка: номер месяца должен быть от 1 до 12.")
else:
    if 1 <= month <= 3:
        quarter = 1
    elif 4 <= month <= 6:
        quarter = 2
    elif 7 <= month <= 9:
        quarter = 3
    else:
        quarter = 4


    if month in (12, 1, 2):
        season = "Зима"
    elif month in (3, 4, 5):
        season = "Весна"
    elif month in (6, 7, 8):
        season = "Лето"
    else: # 9, 10, 11
        season = "Осень"

    print(f"Месяц: {month},квартал: {quarter}, сезон: {season}.")


#5

total_sum = 0
count = 0

print("Вводите оценки (для завершения введите -1):")

while True:
    grade = float(input("Оценка: "))

    if grade == -1:
        break

    total_sum += grade
    count += 1

if count == 0:
    print("Вы не ввели ни одной оценки.")
else:
    average = total_sum / count

    if average >= 90:
        letter = 'A'
    elif average >= 80:
        letter = 'B'
    elif average >= 70:
        letter = 'C'
    elif average >= 60:
        letter = 'D'
    else:
        letter = 'F'

    print(f"Средний балл: {average:.2f}")
    print(f"Итоговая оценка: {letter}")