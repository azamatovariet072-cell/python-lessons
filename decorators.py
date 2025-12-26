# декоратор в Python - это функция, которое принимает другую функцию как
# аргумент, модуфитцирует или как-то расширает ее, а затем возврошает навую
# функцию. 

# Декораты часто принимаются, чтобы не дублировать код. Принимаются например
# для логирование, проверка прав, измерения время выполнения.


# Как передать функцию в функцию?
def outer(foo):
    foo()
    print("Я выполнил функцию переланую в аргумент")

def inner():
    print("---Я функция inner и я выполняюсь---")

outer(inner)

# Шаюлон декоротара
# def нозвания_декоротара(func):
#   def wrapper():
#       код до выпонение func
#       func()
#       код после выпонение function
#   return wrapper

import time

# time.time() - возврошает количество секунд прошедших с 1 января 1970 (Epoch)
# print( time.time() )

def gag_decorator(func):
    def wrapper():
        print("Привет")
        func()
        print("Пока")
    return wrapper

def speedtest_decorator(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print(f"Функция выполнилась за: {end - start} сек.")
    return wrapper

# применение декоратора с помощью @нозвание_декоратора
# декораторы можно номлоивать пирог

@speedtest_decorator
@gag_decorator
def show_pi():
    for i in range(1, 100000000):
        i * 100
    print("3.141592635...")

show_pi()

# Старый метод тмпользовани декоратора:
# decorated = gag_decorated(show_pi)
# decorated()