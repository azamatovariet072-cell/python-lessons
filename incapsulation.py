class Dinosaur:
    species = ""
    max_height = 0
    max_weight = 0
    _average_speed = 0
    __claw_length = 0

    def __init__(
        self,
        species,
        max_height,
        max_weight,
        average_speed,
        claw_leight
    ):
        self.species = species
        self.max_height = max_height
        self.max_weight = max_weight
        self._average_speed = average_speed
        self.__claw_length = claw_leight

    def __dcdi(self):
        import math
        l = self.__claw_length ** 2
        m = math.sqrt(self.max_weight)
        result = (l * m * 1.5) / 1000

        return result
    def estimate_injuries(self):
        result = self.__dcdi()

        if result < 10:
            print(f"Если вас атоковал {self.species}, то у вас бы осталься глубокий парез")
        elif result >= 10 and result <= 100:
            print(f"Если вас атоковал {self.species}, то вас бы критически ранил")
        elif result >= 100 and result <= 1000:
            print(f"Если вас атоковал {self.species}, то вас бы распротошило")
        elif result >= 1000 and result <= 10000:
            print(f"Если вас атоковал {self.species}, то от вас бы мокрого место не осталось")
        else:
            print("Молитесь.")

trex = Dinosaur("T-Rex", 13, 8000, 72, 18)
trex.estimate_injuries()