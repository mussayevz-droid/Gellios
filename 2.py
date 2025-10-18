class product:
    def __init__(self, price):
        self.__price = price

    def set_discuont(self, percent):
        discuont = self.__price * (percent / 100) 
        new_price = self.__price - discuont
        if new_price < 0:
            self.__price = 0 
        else:
            self.__price = new_price

    def final_price(self):
        return self.__price          
    
p = product(1000)
p.set_discuont(20)
print(p.final_price())