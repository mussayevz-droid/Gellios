class Order:
    def __init__(self, items):
        self.items = items

    def calculate_total(self):
        return sum(self.items)


class DineInOrder(Order):
    def calculate_total(self):
        return super().calculate_total() * 1.1


class TakeAwayOrder(Order):
    def calculate_total(self):
        return super().calculate_total()


class DeliveryOrder(Order):
    def calculate_total(self):
        return super().calculate_total() * 1.1


o1 = DineInOrder([100, 50])
o2 = TakeAwayOrder([100, 50])
o3 = DeliveryOrder([100, 50])

print(f"{o1.calculate_total():.2f}")
print(f"{o2.calculate_total():.2f}")
print(f"{o3.calculate_total():.2f}")