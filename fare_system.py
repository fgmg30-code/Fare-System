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
        # 13.00 covers the first 4 km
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
    """ A tricycle: a Vehicle that also has a barangay."""
    
    def __init__(self, plate_number, capacity, barangay):
        #Send capacity and plate number up to Vehicle
        super().__init__(plate_number, capacity)
        #Private attribute: The barangay this tricycle serves
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
        #20.00 covers the first 2 km
            return 20.00
        #Add 5.00 for each km after the first 2 km
        return round(20.00 + (distance_km - 2) * 5.00, 2)

    def describe(self):
        #Must match the required format exactly
        return (f"Tricycle {self.get_plate_number()}|"
                f"Barangay: {self.__barangay} | Seats: {self.get_capacity()}")

# ===== Test code (Part 6 only) =====

jeep = Jeepney("NXT 4521", 22, "Cubao - Quiapo")
trike = Tricycle("TRX 108", 3, "San Isidro")

print(jeep.describe())
print(f"Jeepney fare, 3 km: {jeep.compute_fare(3):.2f}")
print(f"Jeepney fare, 10 km: {jeep.compute_fare(10):.2f}")

print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5):.2f}")
