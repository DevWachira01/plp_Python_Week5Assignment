# Base Class
class Smartphone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

# Child Class (Inheritance)
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, camera_quality):
        super().__init__(brand, model)  # inherit brand and model
        self.camera_quality = camera_quality
    
    def take_photo(self):
        print(f"{self.brand} {self.model} takes a photo with {self.camera_quality}MP camera.")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy A12")
phone2 = SmartphonePro("Apple", "iPhone 14", 48)

# Use methods
phone1.call("12345")
phone2.call("98765")
phone2.take_photo()


#Question 2 

# Base class
class Vehicle:
    def move(self):
        pass  # just a placeholder

# Child classes with different move() behavior
class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

# Create objects
car = Car()
plane = Plane()
boat = Boat()

# Call the same method but get different results
car.move()
plane.move()
boat.move()

