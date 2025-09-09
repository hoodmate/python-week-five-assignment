"""
Master script to run both assignments together
"""

print("🎓 OBJECT-ORIENTED PROGRAMMING ASSIGNMENTS")
print("=" * 60)

# Run Assignment 1
print("\n" + "🏗️ " * 10)
exec(open('scripts/assignment1_superhero_class.py').read())

print("\n" + "🎭 " * 10)
# Run Assignment 2  
exec(open('scripts/assignment2_polymorphism_challenge.py').read())

print("\n🎉 ASSIGNMENTS COMPLETE!")
print("\nKey OOP Concepts Demonstrated:")
print("✅ Classes and Objects")
print("✅ Constructors (__init__)")
print("✅ Inheritance (Hero → Superhero/Villain)")
print("✅ Encapsulation (private __health attribute)")
print("✅ Polymorphism (Vehicle.move() implemented differently)")
print("✅ Method Overriding")
print("✅ Abstract Base Classes")
print("✅ Getters and Setters")
