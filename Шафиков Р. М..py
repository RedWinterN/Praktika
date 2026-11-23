#Практическая 1
#1.
st = input("Введите значение: ")
print("Значение:", st, "Тип данных:", type(st))

num = int(st)
print("Значение:", num, "Тип данных:", type(num))

st2 = str(num)
print("Значение:", st2, "Тип данных:", type(st2))

#2
numb = int(input("Введите число: "))
res = -abs(numb)
print(res)

#3
cap = int(input("Вместимость: "))
on = int(input("Загруженность: "))
wait = int(input("Ожидающие: "))

free = cap - on
if wait > free:
    bad_luck = wait - free
else:
    bad_luck = 0

print(f"{bad_luck} пассажиров осталось")

#4
name = input("Введите имя пользователя: ")
print("Привет,", name + "¡")
print("тевирП'",name[::-1] + "!")

#5

first = float(input("Введите первое число: "))
second = float(input("Введите второе число: "))

resl = first * second
print("Произведение:", resl)