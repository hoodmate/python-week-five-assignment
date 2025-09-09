"""
Assignment 1: Design Your Own Class - Superhero Edition! 🦸‍♂️
This demonstrates classes, constructors, inheritance, and encapsulation.
"""

class Hero:
    """Base Hero class demonstrating encapsulation and basic OOP concepts"""
    
    def __init__(self, name, real_name, health=100):
        self.name = name
        self.real_name = real_name
        self.__health = health  # Private attribute (encapsulation)
        self.is_active = True
        
    # Getter method for private health attribute
    def get_health(self):
        return self.__health
    
    # Setter method with validation
    def set_health(self, health):
        if 0 <= health <= 100:
            self.__health = health
        else:
            print("Health must be between 0 and 100!")
    
    def introduce(self):
        return f"I am {self.name}!"
    
    def use_power(self):
        return f"{self.name} uses their basic heroic abilities!"
    
    def take_damage(self, damage):
        self.__health = max(0, self.__health - damage)
        if self.__health == 0:
            self.is_active = False
            return f"{self.name} has been defeated!"
        return f"{self.name} took {damage} damage. Health: {self.__health}"

class Superhero(Hero):
    """Superhero class inheriting from Hero"""
    
    def __init__(self, name, real_name, superpower, weakness, health=100):
        super().__init__(name, real_name, health)  # Call parent constructor
        self.superpower = superpower
        self.weakness = weakness
        self.power_level = 50
        
    def use_power(self):  # Method overriding
        if self.is_active:
            return f"{self.name} unleashes {self.superpower}! 💥"
        return f"{self.name} is too weak to use their power!"
    
    def reveal_identity(self):
        return f"My real name is {self.real_name}!"
    
    def power_up(self):
        self.power_level = min(100, self.power_level + 20)
        return f"{self.name} powered up! Power level: {self.power_level}"

class Villain(Hero):
    """Villain class inheriting from Hero"""
    
    def __init__(self, name, real_name, evil_scheme, health=100):
        super().__init__(name, real_name, health)
        self.evil_scheme = evil_scheme
        self.minions = 0
        
    def use_power(self):  # Method overriding
        if self.is_active:
            return f"{self.name} executes their evil plan: {self.evil_scheme}! 😈"
        return f"{self.name} has been thwarted!"
    
    def recruit_minions(self, count):
        self.minions += count
        return f"{self.name} recruited {count} minions! Total: {self.minions}"

# Demonstration
print("=== ASSIGNMENT 1: SUPERHERO CLASS SYSTEM ===\n")

# Create superhero objects
superman = Superhero("Superman", "Clark Kent", "Super Strength", "Kryptonite")
batman = Superhero("Batman", "Bruce Wayne", "Detective Skills", "No superpowers")
joker = Villain("The Joker", "Unknown", "Chaos and mayhem")

print("🦸‍♂️ HERO INTRODUCTIONS:")
print(superman.introduce())
print(batman.introduce())
print(joker.introduce())

print("\n💪 USING POWERS:")
print(superman.use_power())
print(batman.use_power())
print(joker.use_power())

print("\n🔋 POWER MANAGEMENT:")
print(batman.power_up())
print(joker.recruit_minions(5))

print("\n🩺 HEALTH SYSTEM (Encapsulation Demo):")
print(f"Superman's health: {superman.get_health()}")
print(superman.take_damage(30))
print(f"Superman's health after damage: {superman.get_health()}")

print("\n🎭 IDENTITY REVEAL:")
print(superman.reveal_identity())
print(batman.reveal_identity())

print("\n" + "="*50)
