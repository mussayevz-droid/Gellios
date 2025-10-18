class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self):
        pass


class Warrior(Character):
    def attack(self):
        return f"{self.name} бьёт мечом на {self.attack_power}"


class Mage(Character):
    def attack(self):
        return f"{self.name} колдует на {self.attack_power}"


class Archer(Character):
    def attack(self):
        return f"{self.name} стреляет из лука на {self.attack_power}"


c1 = Warrior("Тор", 100, 15)
c2 = Mage("один", 80, 20)
c3 = Archer("локи", 90, 12)

print(c1.attack())
print(c2.attack())
print(c3.attack())