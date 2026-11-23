#%%
#Практическая 4
#1
def calc(operation: str, value_1: int, value_2: int):
    if operation == '+':
        return value_1 + value_2
    elif operation == '-':
        return value_1 - value_2
    elif operation == '*':
        return value_1 * value_2
    elif operation == '/':
        if value_2 == 0:
            return "Ошибка: деление на ноль"
        return value_1 // value_2 if value_1 % value_2 == 0 else value_1 / value_2
    else:
        return "Неизвестная операция"

print(calc('+', 4, 7))
print(calc('-', 15, 18))
print(calc('*', 5, 5))
print(calc('/', 49, 7))


def get_month(month_number: int):

    if not (1 <= month_number <= 12):
        return "Некорректный номер месяца"

    if 1 <= month_number <= 3:
        quarter = "1"
    elif 4 <= month_number <= 6:
        quarter = "2"
    elif 7 <= month_number <= 9:
        quarter = "3"
    else:
        quarter = "4"

    if month_number in [12, 1, 2]:
        season = "Зима"
    elif month_number in [3, 4, 5]:
        season = "Весна"
    elif month_number in [6, 7, 8]:
        season = "Лето"
    else:
        season = "Осень"

    return f"Месяц {month_number}, квартал {quarter}, сезон {season}"

print(get_month(7))


#2
def count_char(sentence: str):
    char_dict = {}
    for char in sentence:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict


text = "четыре арбуза на столе"
res_dict = count_char(text)
print(f"Словарь символов: {res_dict}")


#3
def count_m_z(text: str):
    count = 0
    for char in text:
        if 'm' <= char <= 'z':
            count += 1
    return count

string = "qwertyuiopasdfghjklzxcvbnm"
print(f"Количество символов от 'm' до 'z': {count_m_z(string)}")
#%%
