class Vehicle:
    def vehicle_info(Self):
        print("Inside vehicle class")

class Car(Vehicle):
    def car_info(self):
        print("inside car class")

class Truck(Vehicle):
    def truck_info(self):
        print("inside truck class")

#sports car can inhertis properties of vehicle and car
class SportsCar(Car,Vehicle):
    def sports_car_info(Self):
        print("Inside sports car class")

#create object
s_car = SportsCar()

#calling methods
s_car.vehicle_info()
s_car.car_info()

s_car.sports_car_info()