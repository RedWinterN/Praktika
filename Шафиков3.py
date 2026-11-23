#Практическая_3
#1

string_list = ["Меч", "Корона", "Лук", "Стрела"]

search = input("Введите строку для поиска: ")

if search in string_list:
    index = string_list.index(search)
    print(f"Строка '{search}' найдена. Индекс элемента: {index}")
else:
    print(f"Строки '{search}' нет в списке.")


#2

duplicated_list = [1, 2, 2, 3, 4, 4, 4, 5, "король", "король"]


now_list = list(set(duplicated_list))

print("Очищенный список:", now_list)


#3

elements = ["Skyrim", "Oblivion", "Dragon's Dogma 2", "Skyrim", "Oblivion", "Oblivion"]

count = {}

for item in elements:
    if item in count:
        count[item] += 1
    else:
        count[item] = 1

print("Результат")
for key, value in count.items():
    print(f"Элемент '{key}' встречается {value} раз(а)")


#4

numbers = [19, 55, 23, 14, 42, 14, 700]

min_number = min(numbers)

numbers.remove(min_number)

print(f"Минимальное число: {min_number}")
print("Список после удаления минимального числа:", numbers)