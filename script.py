class Student:

    def __init__(self, name: str, age: int, grade_level: str, average_score: float = 0.0):

        self.name = name
        self.age = age
        self.grade_level = grade_level
        self.average_score = average_score

    def update_score(self, new_score: float):

        if 0.0 <= new_score <= 100.0:
            self.average_score = new_score
            print(f"✅ Середній бал {self.name} оновлено до {new_score}.")
        else:
            print(f"❌ Помилка: Неприпустимий бал {new_score}. Оцінка не оновлена.")

    def get_status(self) -> str:

        if self.average_score >= 90.0:
            return "Відмінник"
        elif self.average_score >= 75.0:
            return "Добре навчається"
        elif self.average_score >= 50.0:
            return "Задовільно"
        else:
            return "Потрібна підтримка"

    def display_profile(self):

        status = self.get_status()
        print("-" * 30)
        print(f"👤 Профіль учня: **{self.name}**")
        print(f"   - Вік: {self.age} років")
        print(f"   - Клас: {self.grade_level}")
        print(f"   - Середній бал: {self.average_score:.2f}")
        print(f"   - Статус: **{status}**")
        print("-" * 30)


print("✨ **Система управління учнями EduTrack** ✨\n")

student1 = Student("Іванченко Петро", 15, "10-А", 88.5)
student2 = Student("Коваленко Марія", 14, "9-Б", 95.0)
student3 = Student("Сидоренко Олег", 16, "11-В", 45.2)

print("### Початкові профілі учнів:")
student1.display_profile()
student2.display_profile()
student3.display_profile()

print("\n--- Демонстрація дій (методів) ---\n")

print(f"📝 Оновлення балу для {student3.name}...")
student3.update_score(78.9) 

print(f"📝 Спроба оновити бал для {student1.name} на невірне значення...")
student1.update_score(105.0)

print("\n### Оновлені профілі учнів:")
student1.display_profile()
student2.display_profile()
student3.display_profile()