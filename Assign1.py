# Base class
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        return f"I am {self.name} from {self.origin}, and my power is {self.power}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"

# Subclass demonstrating inheritance and polymorphism
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} soars through the sky at {self.flight_speed} km/h using {self.power}!"

# Another subclass
class TechHero(Superhero):
    def __init__(self, name, power, origin, gadgets):
        super().__init__(name, power, origin)
        self.gadgets = gadgets

    def use_power(self):
        return f"{self.name} deploys {', '.join(self.gadgets)} to unleash {self.power}!"

# Example usage
hero1 = FlyingHero("Skyblade", "Wind Manipulation", "Cloud City", 800)
hero2 = TechHero("Circuit", "Cyber Control", "Neo-Tokyo", ["Drone Swarm", "EMP Blaster"])

print(hero1.introduce())
print(hero1.use_power())
print(hero2.introduce())
print(hero2.use_power())
