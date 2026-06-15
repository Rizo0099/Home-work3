from abc import ABC, abstractmethod

class Character(ABC):
    def __init__(self, name: str, hp: int = 100):
        self.name = name
        self.__hp = hp

    @property
    def hp(self):
        return self.__hp

    @hp.setter
    def hp(self, value):
        if value < 0:
            self.__hp = 0
        else:
            self.__hp = value

    @abstractmethod
    def attack(self):
        pass

    def take_damage(self, value):
        self.hp -= value


class Warrior(Character):
    def __init__(self, name: str, hp: int = 100):
        super().__init__(name, hp)

    def attack(self):
        print(f"{self.name} ударил мечом")


class Mage(Character):
    def __init__(self, name: str, hp: int = 100):
        super().__init__(name, hp)

    def attack(self):
        print(f"{self.name} использовал заклинание")
w = Warrior("Артур")
m = Mage("Мерлин")

w.attack()
m.attack()

m.take_damage(30)
print(m.hp)