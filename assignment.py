#QUESTION ONE
# Base class: Superhero
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"I am {self.name}, protector of {self.city}!")
        print(f"My power is {self.power}.")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Subclass: TechHero (inherits from Superhero)
class TechHero(Superhero):
    def __init__(self, name, power, city, gadget):
        super().__init__(name, power, city)
        self.gadget = gadget

    # Overriding the use_power() method
    def use_power(self):
        print(f"{self.name} activates {self.gadget} to enhance {self.power}!")

# Another subclass: MysticHero (inherits from Superhero)
class MysticHero(Superhero):
    def __init__(self, name, power, city, spell):
        super().__init__(name, power, city)
        self.spell = spell

    def use_power(self):
        print(f"{self.name} casts {self.spell} to channel {self.power}!")


#Testing the classes 
hero1 = TechHero("Iron Sentinel", "super strength", "Neo City", "Power Suit")
hero2 = MysticHero("Arcane Shadow", "dark magic", "Eldoria", "Shadow Bind")

hero1.introduce()
hero1.use_power()

print()

hero2.introduce()
hero2.use_power()


#QUESTION TWO
class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚤")


#polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
