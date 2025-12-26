# Функция def - это крнструкция,  которая позволяет создать блок кода
# и преиспользовать его дальше в коде
# (def - define - обьяить)

# def  нозвание-функции(аргументы, ...):
#   ... код

# DRY - DON't Repeat Yourself - Не повторяй себя

def sey_hello():
    print("Hello")

sey_hello()
sey_hello()

# Аргументы функции
def two_plus(a, b):
    print(a + b)

two_plus(5, 5) # a = 5, b = 5
two_plus(2, 9) # a = 2, b = 9
two_plus("ari", "et") # a = "ari", b = "et"

def say_hello(name):
    print(f"Привет, {name}")

sey_hello("Arite") # name = "Ariet"


# Ключовые слова return - позволяет "вернуть" зночание из функции
def multiply(a, b, c):
    return a * b * c

x = multiply(2, 5, 9)
print(x * 20)

def divibe(a, b):
    # a = 5, b = 2
    if a == 0 or b == 0:
        return 0 
    else:
        return a / b
    
y = divibe(5, 2)
print(y)

# Стондартные зночеия у аргументов
def get_sum(a = 1, b = 1):
    return a + b 

x = get_sum(5)
print(x)



# def minus_and_multiply(a,b,):
#     print(a * b - 15)

# minus_and_multiply(3,23) 


# def calculate_area(a, b):
#     return a * b

# x = calculate_area(10, 6)
# print(x)

# def say_wassup(name):
#     print("Привет", name)

# say_wassup("Ариет")

# def repeat_string(text,count):
#     return text * count

# a = repeat_string("Адилет сколько тебе лет:", 5)
# print(a)

def maximum(a, b, c):
    if a > b and a > c:
        return(a)
    elif b > a and b > c:
        return(b)
    else:
        return(c)
print(maximum(7, 14, 69))

def curcle_arae(radius):
    return 3.14 * radius ** 2

x = float(input("Введите радиус: ")) 
curcle_arae(x)