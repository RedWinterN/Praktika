#%%
#Практическая 6
class Student:
    def __init__(self, name, group, grades, number):
        self.name = name
        self.group = group
        self.grades = list(grades)
        self.__number = number

    def add_grade(self, grade):
        self.grades.append(grade)

    def get_average(self):
        if len(self.grades) == 0:
            return 0
        return round(sum(self.grades) / len(self.grades), 2)

    def info(self):
        print(f"Имя: {self.name}")
        print(f"Группа: {self.group}")
        print(f"Телефон: {self.__number}")
        print(f"Оценки: {self.grades}")
        print(f"Средний балл: {self.get_average()}\n")


student1 = Student("Александр", "36-64", [4, 5, 5], "+79287954789")
student2 = Student("Николай", "36-63", [5, 3, 5], "+79163242976")
student3 = Student("Остап", "35-44", [3, 4, 3], "+79124764484")

student1.add_grade(5)
student2.add_grade(4)
student3.add_grade(4)

print(f"Средний балл {student1.name}: {student1.get_average()}\n")

student1.info()
student2.info()
student3.info()