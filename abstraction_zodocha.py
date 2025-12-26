# 1
from abc import ABC, abstractmethod

class Speaker(ABC):
    voice = ""

    @abstractmethod
    def say(self, phrase):
        pass

class Poet(Speaker):
    voice = "iamb"

    def say(self, phrase):
        return (f"{self.voice}: {phrase}")

poet = Poet()
print(poet.voice)
print(poet.say("Был месяц май"))

# 2
from abc import ABC, abstractmethod

class Brewable(ABC):
    name = "unknown"

    @abstractmethod
    def brew(self):
        pass

class Espresso(Brewable):
    name = "espresso"

    def brew(self):
        return (f"{self.name}: strong")

class Latte(Brewable):
    name = "latte"

    def brew(self):
        return f"{self.name}: milky"

def serve(drink):
    return (f"Serving {drink.brew()}")

espresso = Espresso()
latte = Latte()

print(serve(espresso))
print(serve(latte))

