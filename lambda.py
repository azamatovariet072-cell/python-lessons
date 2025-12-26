# lambda-функция - это тоже самое что и def, но в коротком виде.
#  у лямбда-функция нет имени (анонимной функция)

# lambda аргумент1, аргумент2, ...: аргумент2 * аргумент1

def power(a, b):
    return a ** b

power_lambda = lambda a, b: a ** b 

print( power(5, 2) )
print( power_lambda(5, 2) )

# map(функция, последовательность) - применяет функцию на каждый элемент
# последовательности

x = ["Apple", "Orange", "Pineapple", "Mango", "Watermelon"]
converted_x = map(lambda a: a * 2, x)

print( list(converted_x) )

# max(), min(), sum()
y = [1, 2, 3, 4, 5, 6]

print( max(y) )
print( min(y) )
print( sum(y) )

# filter(функция, последовательность) - фильтрует список по True и Folse.
# в последовательности останутся только те элементы, которые прошли проветку.

# если_тру if условие else если_фолс

z = [2, 4, 5, 1, 8, 9, 11, 3]
converted_z = filter(lambda a: True if a % 2 == 0 else False, z)

print( list(converted_z) )