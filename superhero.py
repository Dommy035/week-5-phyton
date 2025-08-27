# Base Class
class Superhero:
    def __init__(self, name, power, health):
        self.name = name
        self.power = power
        self.health = health

    def attack(self):
        print(f"{self.name} attacks with {self.power}!")

    def heal(self):
        self.health += 10
        print(f"{self.name} heals and now has {self.health} health.")

    def show_stats(self):
        print(f"Name: {self.name}, Power: {self.power}, Health: {self.health}")

# Subclass
class Villain(Superhero):
    def __init__(self, name, power, health, evil_plan):
        super().__init__(name, power, health)
        self.evil_plan = evil_plan

    # Overriding attack() - Polymorphism
    def attack(self):
        print(f"{self.name} uses dark powers of {self.power} for evil!")

    def reveal_plan(self):
        print(f"{self.name}'s evil plan is: {self.evil_plan}")
hero = Superhero("SolarFlare", "Light Beam", 100)
villain = Villain("DarkShadow", "Shadow Strike", 90, "Take over the city")

hero.show_stats()
hero.attack()
hero.heal()

print("")

villain.show_stats()
villain.attack()
villain.reveal_plan()
