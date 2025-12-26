# Наследование - это принцип ООП, при котором один класс может наследовать
# свойства и методы другого класса

class Animal:
    species = ""
    age = 0
    color = ""

    def __init__(self, species, age, color):
        self.species = species
        self.age = age
        self.color = color

    def eat(self):
        print(f"{self.color} {self.species} покушал")

# class НозваниеКласса(РодительскийКласс):
class Cat(Animal):
    size = ""

    def __init__(self, species, color, age, size):
        super().__init__(species, age, color)
        self.size = size
    
    def meow(self):
        print(f"{self.species} мяукнула")

    def pz(self):
        print(f"{self.color} {self.species}: Щёл по улице и увидел сабаку {self.color} {self.species}:Ты быстро бежишь? Собака: да {self.color} {self.species}: Тогда беги ")

cat = Cat("Кошка", "Рыжый", 6, 30)
cat.pz()