# Абстракция - это выделение общих, существенных характеристик объектов и 
# скрытие второстепенных деталей их реализации. Она позволяет упростить сложные
# системы, создавая общий «шаблон»

from abc import ABC, abstractmethod

# Чтобы сделать абстрактный класс, то есть класс в котором требуются некоторые
# поля и методы надо наследоваться от ABC
class Entity(ABC):

    @property
    def hp(self):
        return 100
    
    @property
    def sp(self):
        return 30
    
    @property
    def dp(self):
        return 1.0
    
    @property
    def damage(self):
        return 1.0
    
    @abstractmethod
    def attace(self):
        pass

    @abstractmethod
    def defend(self):
        pass

    @abstractmethod
    def talk(self):
        pass

class Hero(Entity):
    def __init__(self, hp, sp, dp, damage):
        self.__hp = hp
        self.__sp = sp
        self.__dp = dp
        self.__damage = damage

    @property
    def hp(self):
        return self.__hp
    
    @property
    def sp(self):
        return self.__sp
    
    @property
    def dp(self):
        return self.__dp
    
    @property
    def damage(self):
        return self.__damage
    
    def attack(self, enemy_hp):
        import random
        coof = random.randint(1, int(self.damage))
        random_damage = random.randint(enemy_hp // 10, enemy_hp // 8)

        if coof % 2 == 0:
            random_damage = random.randint(enemy_hp // 3, enemy_hp)

        return random_damage
    
    def talk(self, question):
        if "кошкодевочка" in question:
            return "Мне интересно)"
        return "Мне не интересно."
    
    def defend(self, enemy_damage):
        import random
        coof = enemy_damage // random.randint(int(self.dp), int(self.dp * self.sp))
        return coof
    
alucard = Hero(100, 6.0, 3.0, 2.0)
print( alucard.attack(50) )