n = int(input("количество человек: "))

if n > 0:
    total_age = 0
    for i in range(n):
        age = int(input(f"возраст {i + 1}-го человека: "))
        total_age += age

    average_age = total_age / n
    print(f"Средний возраст: {average_age:.2f}")
else:
    print("Количество человек должно быть больше нуля.")
