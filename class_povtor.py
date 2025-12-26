# Создан класс
class Person:
    first_name = "Адилет"
    last_name = "Касымбаев"
    sex = True
    age = 93

    def salam(self):
        print(self.age)

# В переменную adilet сохранился объект Person
adilet = Person()
print( adilet.first_name )
print( adilet.last_name )

# Вызов метода salam()
adilet.salam()