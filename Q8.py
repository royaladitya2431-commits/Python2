# Base class
class Vehicle:
    def move(self):
        print("Vehicle is moving")


# Subclass Car
class Car(Vehicle):
    def move(self):
        print("Driving on the road")


# Subclass Bicycle
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling on the road")


# Creating objects
car = Car()
bicycle = Bicycle()

# Demonstrating polymorphism
vehicles = [car, bicycle]

for v in vehicles:
    v.move()
    
    
#     ------output----
#     Driving on the road
# Pedaling on the road