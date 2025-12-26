# import time

# # 1
# def greet_logger(func):
#     def wrapper():
#         current_time = time.strftime('%H:%M:%S')
#         print(f"[{current_time}] Вызвана функция: {func.__name__}")
#         func()
#     return wrapper

# @greet_logger
# def say_hi():
#     print("Привет!")



# 2
# def polite(func):
#     def wrapper():
#         print("Здравствуйте!")
#         func()
#         print("До свидания!")
#     return wrapper

# @polite
# def weather():
#     print("Сегодня солнечно.")



# # 3
# def doubler(func):
#     def wrapper():
#         func()
#         func()
#     return wrapper

# @doubler
# def laugh():
#     print("Ха-ха!")




# # 4
# def secret(func):
#     def wrapper():
#         print(" Секретная функция выполняется...")
#         func()
#     return wrapper

# @secret
# def send_message():
#     print("Сообщение отправлено!")



# # 5
# def check_access(func):
#     def wrapper():
#         print("Проверка доступа...")
#         func()
#         print("Доступ разрешён!")
#     return wrapper

# @check_access
# def open_door():
#     print("Дверь открыта.")

