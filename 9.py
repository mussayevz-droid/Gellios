from abc import ABC, abstractmethod

class PaymentSystem(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(PaymentSystem):
    def process_payment(self, amount):
        return f"Оплата {amount} ₽ с кредитной карты обработана."


class CryptoPayment(PaymentSystem):
    def process_payment(self, amount):
        return f"Оплата {amount} ₽ криптовалютой подтверждена."


class BankTransfer(PaymentSystem):
    def process_payment(self, amount):
        return f"Перевод {amount} ₽ через банк выполнен."


cc = CreditCardPayment()
crypto = CryptoPayment()
bank = BankTransfer()

print(cc.process_payment(1000))
print(crypto.process_payment(1000))
print(bank.process_payment(1000))