class SmartWatch:
    def __init__(self, battery=100):
        self.__battery = battery

    def use(self, minutes):
        self.__battery = max(0, self.__battery - minutes // 10)

    def charge(self, percent):
        self.__battery = min(100, self.__battery + percent)

    def get_battery(self):
        return self.__battery
    
watch = SmartWatch()
print(watch.get_battery())  

watch.use(50)
print(watch.get_battery())  

watch.charge(10)
print(watch.get_battery())  

watch.use(600)
print(watch.get_battery())