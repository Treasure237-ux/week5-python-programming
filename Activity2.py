import utils.transport
import utils.session
# polymorphism method1
class Vehicle:
    def __init__(self, type, movement, transport_means):
        self.type = type
        self.movement = movement
        self.transport_means = transport_means
    def move(self):
        return f"The {self.type} is {self.movement} by {self.transport_means}"
    
v1 = Vehicle("Airplane", "Flying✈️✈️", "Air")
v2 = Vehicle("car", "driving🚗🚗", "land")
v3 = Vehicle("boat", "sailing⛵⛵", "sea")

v4 = [v1, v2, v3]

for vehicles in v4:
    print(vehicles.move())

# polymorphism method2
class plane:
    def move(self):
        return "The Airplane is flying"
    
class Car:
    def move(self):
        return "The car is driving"
    
class ship:
    def move(self):
        return "THe ship is sailing"
    
vehicle = [plane(), Car(), ship()]
for vehicles in vehicle:
    print(vehicles.move())

