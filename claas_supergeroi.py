class Geroi:
    Name = ""
    color = ""
    capabilities = ""
    height = 0
    price = ""
    guarantee = ""


    def __init__(self, Name, color, capabilities, height, price, guarantee):
        self.Name = Name
        self.color = color
        self.capabilities = capabilities
        self.height = height
        self.price = price
        self.guarantee = guarantee

    def Gan_don(self):
        print("Нозвание:",self.Name,"|Цвет:",self.color,"|Спасобности:",self.capabilities, "|высота:", self.height, "| Цена:", self.price, "| Горантия:", self.guarantee)

chudo = Geroi("Чудо_Хуй", "Red_Blue", "Глубако_со***ь", 165, "111$", "Похуй")
g1 = Geroi("Скай_Блейд","Blue_White","Воздушный_Рывок",178,"150$","6_месяцев")
g2 = Geroi("Файр_Кинг","Red_Orange","Огненный_Поток",190,"300$","1_год")
g3 = Geroi("Айси_Винд","White_Cyan","Ледяное_Дыхание",165,"120$","3_месяца")
g4 = Geroi("Найт_Шэдоу","Black_Purple","Теневая_Скорость",185,"280$","9_месяцев")
g5 = Geroi("Рок_Гигант","Brown_Grey","Каменная_Броня",210,"500$","2_года")

chudo.Gan_don()
g1.Gan_don()
g2.Gan_don()
g3.Gan_don()
g4.Gan_don()
g5.Gan_don()