from .constants import NOMINAL_AMOUNT_TEXT, SELECT_AMOUNT_TEXT, SELECT_NOMINAL_TEXT

# Функция для отображения счета в кассе
def show_account(account):
    if len(account.items()) > 0:
        for nominal, amount in account.items():
            print(f"{nominal} сом ({amount} купюр)")
    else:
        print("В кассе нет купюр")

# Функция для пополнения счета в кассе
def refill_account(account):
    nominal_amount = int(input(NOMINAL_AMOUNT_TEXT))
    for _ in range(nominal_amount):
        nominal = int(input(SELECT_NOMINAL_TEXT))
        amount = int(input(SELECT_AMOUNT_TEXT))

        if account.get(nominal):
            account[nominal] += amount
        else:
            account[nominal] = NOMINAL_AMOUNT_TEXT