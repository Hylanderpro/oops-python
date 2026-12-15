from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass

    def display_message(self):
        print("Payment Processing Started")


class UPI(Payment):
    def process_payment(self, amount):
        charge = amount * 2 / 100
        print("UPI:", amount + charge)


class CreditCard(Payment):
    def process_payment(self, amount):
        charge = amount * 5 / 100
        print("Credit Card:", amount + charge)


class NetBanking(Payment):
    def process_payment(self, amount):
        print("Net Banking:", amount)


p1 = UPI()
p2 = CreditCard()
p3 = NetBanking()

payments = [p1, p2, p3]

for i in payments:
    i.display_message()
    i.process_payment(1000)
