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


# Create objects
v1 = Car()
v2 = Bicycle()

# Polymorphism demonstration
v1.move()
v2.move()

# -----ouyput-----
# Driving on the road
# Pedaling on the road