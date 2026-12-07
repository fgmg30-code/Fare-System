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
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self.__route = route

    def get_route(self):
        return self.__route

    def set_route(self, route):
        self.__route = route

    def compute_fare(self, distance_km):
        if distance_km <= 4:
            return 13.00
        return round(13.00 + (distance_km - 4) * 1.80, 2)

    def describe(self):
        return(f"Jeepney {self.get_plate_number()} | "
               f"Route: {self.__route} | Seats: {self.get_capacity()}")

j = Jeepney("ABC 123", 16, "Cubao - Quiapo")
# Jeepney ABC 123 |Route: Cubao - Quiapo | Seats: 16

print(f"{j.compute_fare(2):.2f}") #13.00
print(f"{j.compute_fare(4):.2f}") #13.00
print(f"{j.compute_fare(5):.2f}") #14.80
print(f"{j.compute_fare(10):.2f}") #23.80
print(f"{j.compute_fare(4.5):.2f}") #13.90

print(j.get_route()) # Cubao - Quiapo
j.set_route("Divisor - Taft")
print(j.get_route()) # Divisor - Taft
print(j.get_capacity()) # 16 (inherited)
j.set_capacity(0) # Invalid Capacity
print(isinstance(j, Vehicle)) #True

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
