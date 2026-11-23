#%%
#Практическая 5
import json

try:
    with open("students.json", "r", encoding="utf-8") as f:
        students = json.load(f)

    report_students = []
    all_grades = []

    for s in students:
        if "name" not in s or "grades" not in s:
            raise KeyError("В данных студента отсутствует 'name' или 'grades'.")

        if not isinstance(s["name"], str) or not isinstance(s["grades"], list):
            raise TypeError("Неверный тип данных у 'name' или 'grades'.")

        if not all(isinstance(n, (int, float)) for n in s["grades"]):
            raise TypeError(f"Оценки студента {s['name']} должны быть числами.")

        avg = sum(s["grades"]) / len(s["grades"]) if s["grades"] else 0
        report_students.append({"name": s["name"], "average_grade": round(avg, 2)})
        all_grades.extend(s["grades"])

    gen_avg = sum(all_grades) / len(all_grades) if all_grades else 0
    report = {"students": report_students, "general_average_grade": round(gen_avg, 2)}

    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    print("Отчет в report.json")

except FileNotFoundError:
    print("Ошибка: Файл не найден.")
except (KeyError, TypeError) as d:
    print(f"Ошибка валидации данных: {d}")
except json.JSONDecodeError:
    print("Ошибка: Некорректный формат JSON-файла.")

#%%
