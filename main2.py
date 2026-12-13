
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Ім'я: {self.name}")
        print(f"Вік: {self.age} років")

    def sound(self):
        print("Тварина видає звук")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def sound(self):
        print("Собака гавкає: Гав-гав!")

    def info(self):
        super().info()
        print(f"Порода: {self.breed}")


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def sound(self):
        print("Кіт нявкає: Мяу!")

    def info(self):
        super().info()
        print(f"Колір: {self.color}")


dog = Dog("Бобік", 3, "Вівчарка")
cat = Cat("Мурка", 2, "Білий")

print("=== СОБАКА ===")
dog.info()
dog.sound()

print("\n=== КІТ ===")
cat.info()
cat.sound()
