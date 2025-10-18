class FireSpell:
    def cast(self, target):
        return f"{target} наносит урон огнём."


class IceSpell:
    def cast(self, target):
        return f"{target} замораживает."


class HealingSpell:
    def cast(self, target):
        return f"{target} восстанавливает здоровье."


spells = [FireSpell(), IceSpell(), HealingSpell()]
target = "Враг"

for spell in spells:
    print(spell.cast(target))