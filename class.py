# Класс - это специальная конструкция в Python, которая позволяет создавать схему,
# по которой можно будет создать обьект. Класс состоит из свойств и методов

# Свойство класса - по сути как переменная. Имеет название и значение.
# Метод класса - по сути как функция. Относится к классу и ее можно вызвать.

# Встроенный метод класса - чаще всего его название окружено __название__.
# Позволяет изменить что-то в поведении класса.

# Объект - производное от класса. Уже является не схемой, а конкретной вещью.

# class НазваниеКласса:
#   название = значение
# 
#   def __init__(self, поля_которые_нужно_заполнить):
#       self.поле = поле_из_аругмента
# 
#   def название_метода(self, аргументы...):
#       ...код

class Hui:
    first_name = ""
    last_nime = ""
    sur_name = ""
    age = 0
    sex = ""
    weight = 0
    height = 0


    def __init__(self, first_name, last_nime, sur_name, age, sex, weight, height):
        self.first_name = first_name
        self.last_nime = last_nime
        self.sur_name = sur_name
        self.age = age
        self.sex = sex
        self.weight = weight
        self.height = height

    def show_data(self):
        print("ФИО:",self.last_nime, self.first_name, self.sur_name, "| Возраст", self.age, "| Вес", self.weight, "| Рост", self.height)

# Создалься объект Person из класса Person.
# При создании объекта мы указали все данные. 
ar = Hui("Ariet", "Azamatov", "azamatovich",  15, "M", 59, 175)
nh = Hui("Nurhan", "Ahmatov", "Nurbekovich", 17, "M", 60, 175)

ar.show_data()
nh.show_data()