import random

class Drink:
    def __init__(self, name, volume):
        self.name = name
        self.volume = volume
        self.current = volume

    def pour(self):
        if self.current <= 0:
            print(f"{self.name} закончился")
            return
        used = random.randint(50,200)
        used = min(used, self.current)
        self.current -= used
        print(f"Вы вылили {used} мл нопитка {self.name} осталось {self.current} мл")

    def fullfill(self):
        self.current = self.volume
        print(f"Вы наполнили напиток {self.name} занаво")

drink = Drink("Cola", 1000)

drink.pour()
drink.pour()
drink.fullfill()
drink.pour()