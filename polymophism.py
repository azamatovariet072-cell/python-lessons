# Полиморфизм (означает "много форм")
# В ООП это означает, что один и тот же метод может работать по разному в 
# зависимости от класса.

class Duck:
    # def quack(self):
    def speak(self):
        print("КРЯ-КРЯ")

class Cat:
    # def meow(self):
    def speak(self):
        print("Мяу-Мяу")

class Fish:
    # def i_am_fiiiish(self):
    def speak(self):
        print("I AM FIIISH")

dk = Duck()
ct = Cat()
fh = Fish()
object = [dk, ct, fh]

for i in object:
    i.speak()