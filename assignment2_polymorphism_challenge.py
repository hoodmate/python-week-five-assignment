"""
Assignment 2: Polymorphism Challenge! 🎭
This demonstrates polymorphism with different vehicle types.
"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for all vehicles"""
    
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
        self.fuel = 100
        
    @abstractmethod
    def move(self):
        """Abstract method that must be implemented by subclasses"""
        pass
    
    def refuel(self):
        self.fuel = 100
        return f"{self.name} has been refueled! ⛽"
    
    def get_info(self):
        return f"{self.name} - Speed: {self.speed} mph, Fuel: {self.fuel}%"

class Car(Vehicle):
    """Car class implementing Vehicle"""
    
    def __init__(self, name, speed, doors=4):
        super().__init__(name, speed)
        self.doors = doors
        
    def move(self):
        if self.fuel > 0:
            self.fuel -= 10
            return f"🚗 {self.name} is driving on the road at {self.speed} mph!"
        return f"{self.name} is out of fuel!"
    
    def honk(self):
        return f"{self.name} goes BEEP BEEP! 📯"

class Plane(Vehicle):
    """Plane class implementing Vehicle"""
    
    def __init__(self, name, speed, altitude=30000):
        super().__init__(name, speed)
        self.altitude = altitude
        
    def move(self):
        if self.fuel > 0:
            self.fuel -= 20
            return f"✈️ {self.name} is flying through the sky at {self.speed} mph, altitude: {self.altitude} ft!"
        return f"{self.name} needs to land - out of fuel!"
    
    def take_off(self):
        return f"{self.name} is taking off! 🛫"

class Boat(Vehicle):
    """Boat class implementing Vehicle"""
    
    def __init__(self, name, speed, boat_type="sailboat"):
        super().__init__(name, speed)
        self.boat_type = boat_type
        
    def move(self):
        if self.fuel > 0:
            self.fuel -= 15
            return f"⛵ {self.name} ({self.boat_type}) is sailing across the water at {self.speed} mph!"
        return f"{self.name} is stranded at sea!"
    
    def anchor(self):
        return f"{self.name} has dropped anchor! ⚓"

class Bicycle(Vehicle):
    """Bicycle class implementing Vehicle (no fuel needed!)"""
    
    def __init__(self, name, speed, gears=21):
        super().__init__(name, speed)
        self.gears = gears
        self.fuel = 100  # Represents rider's energy
        
    def move(self):
        if self.fuel > 0:
            self.fuel -= 5
            return f"🚴‍♂️ {self.name} is pedaling along at {self.speed} mph!"
        return f"The rider of {self.name} is too tired to continue!"
    
    def ring_bell(self):
        return f"{self.name} goes RING RING! 🔔"

class Spaceship(Vehicle):
    """Spaceship class implementing Vehicle"""
    
    def __init__(self, name, speed, crew_size=5):
        super().__init__(name, speed)
        self.crew_size = crew_size
        
    def move(self):
        if self.fuel > 0:
            self.fuel -= 25
            return f"🚀 {self.name} is zooming through space at {self.speed} mph with {self.crew_size} crew members!"
        return f"{self.name} is floating in space - engines offline!"
    
    def warp_drive(self):
        if self.fuel >= 50:
            self.fuel -= 50
            return f"{self.name} engages warp drive! WHOOSH! 🌌"
        return f"{self.name} doesn't have enough fuel for warp drive!"

# Demonstration function showing polymorphism
def demonstrate_movement(vehicles):
    """Function that works with any Vehicle object - demonstrates polymorphism"""
    print("🎭 POLYMORPHISM IN ACTION:")
    print("All vehicles moving using the same method call, but different behaviors!\n")
    
    for vehicle in vehicles:
        print(f"📊 {vehicle.get_info()}")
        print(f"🏃 {vehicle.move()}")
        print("-" * 40)

# Main demonstration
print("=== ASSIGNMENT 2: POLYMORPHISM CHALLENGE ===\n")

# Create different vehicle objects
vehicles = [
    Car("Lightning McQueen", 200),
    Plane("Boeing 747", 500),
    Boat("Titanic II", 25, "cruise ship"),
    Bicycle("Mountain Bike", 15),
    Spaceship("Enterprise", 50000, 400)
]

# Demonstrate polymorphism
demonstrate_movement(vehicles)

print("\n🎪 SPECIAL ABILITIES (Each class has unique methods):")
print(vehicles[0].honk())  # Car-specific method
print(vehicles[1].take_off())  # Plane-specific method
print(vehicles[2].anchor())  # Boat-specific method
print(vehicles[3].ring_bell())  # Bicycle-specific method
print(vehicles[4].warp_drive())  # Spaceship-specific method

print("\n⛽ REFUELING ALL VEHICLES:")
for vehicle in vehicles:
    print(vehicle.refuel())

print("\n🔄 MOVING AGAIN AFTER REFUEL:")
for vehicle in vehicles:
    print(vehicle.move())

print("\n" + "="*50)
