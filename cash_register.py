# Импорты
# from название_папки.название_файла import название_переменной/функции/*
from engine.constants import *
from engine.functions import *

account = {}

while True:
    option = int(input(MAIN_INPUT_TEXT))

    print("=" * EQUAL_SIGN_MULTIPLIER)
    if option == 1:
        show_account(account)
    elif option == 2:
        refill_account(account)
    elif option == 3:
        account = {}
    else:
        pass
    print("=" * EQUAL_SIGN_MULTIPLIER)