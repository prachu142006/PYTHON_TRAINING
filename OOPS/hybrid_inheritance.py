#hybrid inheriatnce - when one program combine multiple types of inheritance then it called hybrid
class Vehicle:
    def vehicle_info(Self):
        print("Inside vehicle class")

class Car(Vehicle):
    def car_info(self):
        print("inside car class")

class Truck(Vehicle):
    def truck_info(self):
        print("inside truck class")

#sports car can inhertis properties of vehicle and car,and truck
class SportsCar(Car,Truck):
    def sports_car_info(Self):
        print("Inside sports car class")

#create object
s_car = SportsCar()

#calling methods
s_car.vehicle_info()
s_car.car_info()
s_car.truck_info()
s_car.sports_car_info()