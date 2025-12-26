# Сделать класс SimpleCalculator который принимает 2 числа и оператор
# У него будет метод calculate() который посчитает результат

class SimpleCalculator:
    num_a = 0
    num_b = 0
    operator = "+"
    result = 0

    def __init__(self, num_a, num_b, operator):
        self.num_a = num_a
        self.num_b = num_b
        self.operator = operator

    def calculate(self):
        if self.operator == "+":
            print(self.num_a + self.num_b)
        elif self.operator == "-":
            print(self.num_a - self.num_b)
        elif self.operator == "*":
            print(self.num_a * self.num_b)
        elif self.operator == "/":
            print(self.num_a / self.num_b)
        else:
            self.operator = "+"
            print("Был указан неправильный оператор. Установлено значение +.")

a = SimpleCalculator(5, 1, "/")
a.calculate()

# Написать класс Square, у него будут свойства: width(ширина) и height(высота)
# У него будут методы:
# - perimeter() должен посчитать периметр квадрата по ширине и высоте
# - area() должен посчитать площадь квадрата
# - embedded_circle_radius() должен посчитать радиус вписанной окружности (r)

# Написать класс Triangle, у него будут свойства:
# - a это длина 1й стороны, b длина 2й, c длина 3й
# У него будут методы:
# - perimeter() должен посчитать периметр
# - half_perimeter() должен посчитать полупериметр
# - area() должен посчитать площадь квадрата
# - embedded_circle_radius() должен посчитать радиус вписанной окружности (r)
# - angle() должен посчитать углы

# 1
class Square:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def area(self):
        return self.width * self.height
    
    def embedded_circle_radius(self):
        side = min(self.width, self.height)
        return side / 2

s = Square(5, 5)

print("Периметр:", s.perimeter())
print("Площадь:", s.area())
print("Радиус вписанной окружности:", s.embedded_circle_radius())



# 2
import math

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def half_perimeter(self):
        return self.perimeter() / 2

    def area(self):
        p = self.half_perimeter()
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def embedded_circle_radius(self):
        return self.area() / self.half_perimeter()

    def angles(self):
        a, b, c = self.a, self.b, self.c
        A = math.degrees(math.acos((b*b + c*c - a*a) / (2*b*c)))
        B = math.degrees(math.acos((a*a + c*c - b*b) / (2*a*c)))
        C = 180 - A - B
        return A, B, C

t = Triangle(3, 4, 5)

print("Периметр:", t.perimeter())
print("Полупериметр:", t.half_perimeter())
print("Площадь:", t.area())
print("Радиус вписанной окружности:", t.embedded_circle_radius())
print("Углы треугольника:", t.angles())