class Account:
    def __init__(self, owner_name, acc_num, start_balance, secret_code):
        self.owner = owner_name
        self.__acc_num = acc_num
        self.__balance = start_balance
        self.__pin = secret_code

    def show_account_number(self, code):
        if code != self.__pin:
            return "Неверный PIN-код."
        return f"Ваш номер счёта: {self.__acc_num}"

    def add_funds(self, amount, code):
        if code != self.__pin:
            return "Доступ запрещён: неверный PIN."
        if amount <= 0:
            return "Сумма должна быть больше нуля."
        self.__balance += amount
        return f"Пополнение на {amount} сом выполнено. Текущий баланс: {self.__balance} сом."

    def take_funds(self, amount, code):
        if code != self.__pin:
            return "Неверный PIN-код."
        if amount <= 0:
            return "Сумма снятия должна быть положительной."
        if amount > self.__balance:
            return "Недостаточно средств для снятия."
        self.__balance -= amount
        return f"Вы сняли {amount} сом. Остаток на счёте: {self.__balance} сом."

    def check_balance(self, code):
        if code != self.__pin:
            return "Ошибка: неверный PIN."
        return f"Текущий баланс: {self.__balance} сом."


user_acc = Account("Алим", 4217637888609, 1000, 1234)

print(user_acc.owner)
print(user_acc.show_account_number(1234))
print(user_acc.add_funds(500, 1234))
print(user_acc.take_funds(200, 1234))
print(user_acc.check_balance(1234))
print(user_acc.check_balance(9999))  # неправильный PIN
