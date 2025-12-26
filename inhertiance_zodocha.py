# 1
# class Person:
#     Custamer = ""
#     Manager = ""
#     Owner = ""

#     def __init__(self, Custamer, Manager, Owner):
#         self.Custamer = Custamer
#         self.Manager = Manager
#         self.Owner = Owner

#     def Cus(self):
#         print(f"{self.Custamer} Жду с нетерьпением! Когда выйдет новое колекция?")

#     def Man(self):
#         print(f"{self.Manager} Коллекция выйдет скоро. Спосибо за интерес!")

#     def Ow(self):
#         print(f"{self.Owner} Нужно ускорить выпуск новой колекции.")



# person = Person("Покупатель:", "Менеджер:", "Владелец")
# person.Cus(), person.Man(), person.Ow()

# 2
class Jewelry:
    def __init__(self, name):
        self.name = name

    def describe(self):
        print(f'Украшение "{self.name}"')

class Ring(Jewelry):
    def __init__(self, name, size):
        super().__init__(name)
        self.size = size

    def describe(self):
        print(f'Кольцо "{self.name}", размер {self.size}')

class Earrings(Jewelry):
    def __init__(self, name, clasp):
        super().__init__(name)
        self.clasp = clasp

    def describe(self):
        print(f'Серьги "{self.name}", застёжка: {self.clasp}')

class Pendant(Jewelry):
    def __init__(self, name, material):
        super().__init__(name)
        self.material = material

    def describe(self):
        print(f'Подвеска "{self.name}", цепочка из {self.material}')

items = [
    Ring("Гранатовая искра", 17.5),
    Earrings("Белый жемчуг", "крючок"),
    Pendant("Лунный свет", "серебро")
]

for item in items:
    item.describe()