class Hero:
    def __init__(self, name: str, power: int):
        self.name = name
        self.health = 100
        self.power = power
    
    def attack(self) -> int:
        return self.power

# TODO: Implement the Warrior and Mage classes
class Warrior(Hero):
    def __init__(self, name, power):
        self.name = name
        self.power = power
    
    def attack(self) -> int:
        return self.power + 10
    

class Mage(Hero):
    def __init__(self, name, power):
        self.name = name
        self.power = power
    
    def attack(self) -> int:
        return self.power + 20

# TODO: Implement the battle function
def show_attack(obj):
    print(f"{obj.name} attacks with {obj.attack()} damage!")


# Do not modify the following code
warrior = Warrior("Bob", 20)
mage = Mage("Alice", 15)

show_attack(warrior)  
show_attack(mage)    
