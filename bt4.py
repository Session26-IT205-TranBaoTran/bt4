from abc import ABC, abstractmethod

class Equipment(ABC):
    def __init__(self, name: str, base_damage: float):
        self._name = name
        self._base_damage = base_damage

    @property
    def name(self):
        return self._name

    @property
    def base_damage(self):
        return self._base_damage

    @abstractmethod
    def calculate_total_damage(self) -> float:
        pass


class Weapon(Equipment):
    def __init__(self, name: str, base_damage: float, sharpness: float):
        super().__init__(name, base_damage)
        self._sharpness = sharpness

    @property
    def sharpness(self):
        return self._sharpness

    def calculate_total_damage(self) -> float:
        return self._base_damage * self._sharpness


class IronSword(Weapon):
    def __init__(self, name: str, base_damage: float, sharpness: float, weight: float):
        super().__init__(name, base_damage, sharpness)
        self._weight = weight

    def calculate_total_damage(self) -> float:
        base_dmg = super().calculate_total_damage()
        return base_dmg + (self._weight * 0.5)


class MagicSword(Weapon):
    def __init__(self, name: str, base_damage: float, sharpness: float, mana_bonus: float):
        super().__init__(name, base_damage, sharpness)
        self._mana_bonus = mana_bonus

    def calculate_total_damage(self) -> float:
        base_dmg = super().calculate_total_damage()
        return base_dmg + (self._mana_bonus * 1.5)


class BlacksmithSystem:
    def __init__(self):
        self.inventory = []

    def add_to_inventory(self, item: Equipment):
        self.inventory.append(item)

    def calculate_all_damage(self) -> float:
        total = 0.0
        for item in self.inventory:
            total += item.calculate_total_damage()
        return total

    def show_inventory(self):
        print(f"{'Tên vũ khí':<25} | {'Sát thương tổng':<15}")
        print("-" * 45)
        for item in self.inventory:
            print(f"{item.name:<25} | {item.calculate_total_damage():<.2f}")
        print("-" * 45)
        print(f"{'Tổng sát thương kho đồ:':<25} | {self.calculate_all_damage():<.2f}")


if __name__ == "__main__":
    blacksmith = BlacksmithSystem()

    iron_sword = IronSword("Kiếm Sắt Rỉ", base_damage=50, sharpness=1.2, weight=10.0)
    magic_sword = MagicSword("Thần Kiếm Excalibur", base_damage=80, sharpness=1.5, mana_bonus=30.0)
    basic_weapon = Weapon("Rìu Chiến", base_damage=60, sharpness=1.1)

    blacksmith.add_to_inventory(iron_sword)
    blacksmith.add_to_inventory(magic_sword)
    blacksmith.add_to_inventory(basic_weapon)

    blacksmith.show_inventory()