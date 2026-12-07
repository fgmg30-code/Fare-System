# CS3 Pair Assessment: Fare System
# Authors: Freya Gabrielle M. Gayatin | Ruzelle Joy T. Barluado
# Section: 9-Sodium

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for every public vehicle."""
    
    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
        
    def get_plate_number(self):
        return self.__plate_number
    
    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number
        
    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity):
        if isinstance(capacity, int) and capacity > 0:
            self.__capacity = capacity
        else:
            print("invalid capacity")
            
    # set_capacity only accepts a whole number greater than 0.
    # Otherwise, print "Invalid capacity." and keep the old value.
    
    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass
    
# ===== Jeepney class (Developer A) =====

class Jeepney(Vehicle):
    """ A jeepney: A Vehicle that also has a route."""
    
    def __init__(self, plate_number, capacity, route):
        # Send plate number and capacity up to Vehicle
        super().__init__(plate_number, capacity)
        # Private Attribute: the route this jeepney travels
        self.__route = route

    def get_route(self):
        return self.__route

    def set_route(self, route):
        self.__route = route

    def compute_fare(self, distance_km):
         13.00 covers the first 4 km
        if distance_km <= 4: 
            return 13.00
        # Add 1.80 for each km after the first 4 km
        return round(13.00 + (distance_km - 4) * 1.80, 2)

    def describe(self):
        # Must match required format exactly
        return(f"Jeepney {self.get_plate_number()} | "
               f"Route: {self.__route} | Seats: {self.get_capacity()}")

# ===== Tricycle class (Developer B) =====

class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            return 20.00
        return round(20.00 + (distance_km - 2) * 5.00, 2)

    def describe(self):
        return (f"Tricycle {self.get_plate_number()}|"
                f"Barangay: {self.__barangay} | Seats: {self.get_capacity()}")

t = Tricycle("XYZ 789", 3, "Poblacion")

print(t.describe())

# Tricycle XYZ 789 | Barangay: Poblacion | Seats: 3

print(f"{t.compute_fare(1):.2f}") #20.00
print(f"{t.compute_fare(2):.2f}") #20.00
print(f"{t.compute_fare(3):.2f}") #25.00
print(f"{t.compute_fare(6):.2f}") #40.00

print(t.get_barangay()) #Poblacion
t.set_barangay("San Isidiro")
print(t.get_barangay()) #San Isidiro
print(t.get_capacity()) #3
t.set_capacity(-1) # Invalid Capacity
print(isinstance(t, Vehicle)) # True

# ===== Test code (Part 6 only) =====
