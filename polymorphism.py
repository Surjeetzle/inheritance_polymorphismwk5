class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")

class Car(Vehicle):
    def move(self):
        return "Car is driving on the road"

class Plane(Vehicle):
    def move(self):
        return "Plane is flying in the sky"

class Boat(Vehicle):
    def move(self):
        return "Boat is sailing on the water"


# Create a list of vehicles
vehicles = [Car(), Plane(), Boat()]

# Polymorphism: same method, different behavior
for v in vehicles:
    print(v.move())
