# 1
# def decorate_name(name):
#     print(f"***{name}***")

# decorate_name("ari")

# 2
# def two_plus(a, b):
#     print(a * b)

# two_plus(7, 2)


# 3
# def say_hello(name):
#     print(f"Привет, {name}")

# say_hello("adilet")
# if say_hello():
#     print("Привет, гость")


# 4
# def cube(x):
#     return x ** 3

# print(cube(3))
# print(cube(-2))

# 5
# def subtract(a, b):
#     return a - b

# print(subtract(10, 3))  
# print(subtract(2, 9))   






# 1
# import random

# def encrypt_name(name):
#     result = ""
#     for ch in name:
#         if ch.isalpha():
#             if ch.islower():
#                 result += 'a' if ch == 'z' else chr(ord(ch) + 1)
#             else:
#                 result += 'A' if ch == 'Z' else chr(ord(ch) + 1)
#         else:
#             result += ch
#     return result

# print(encrypt_name("Ariet"))


# 2
# def smart_calc(a, b, op='+'):
#     if op == '+':
#         return a + b
#     elif op == '-':
#         return a - b
#     elif op == '*':
#         return a * b
#     elif op == '/':
#         if b == 0:
#             return "Деление на ноль"
#         return a / b
#     else:
#         return "Неизвестная операция"

# print(smart_calc(5, 2))    
# print(smart_calc(5, 2, '*')) 
# print(smart_calc(10, 0, '/')) 
# print(smart_calc(7, 3, '%')) 


# 3
# def say_hello(name, times=1):
#     for _ in range(times):
#         print(f"Привет, {name}")

# say_hello("Адилет", 10)

# 4
# def average(nums):
#     return sum(nums) / len(nums) if nums else 0

# print(average([2, 4, 6]))  
# print(average([10]))         


# 5
# import random

# def reverse_random(words):
#     if not words:
#         return ""
#     word = random.choice(words)
#     return word[::-1]

# print(reverse_random(["code", "python", "music"]))