#Base class
class Vehicle:
    def Vehicle_info(self):
        print("This is a vehicle")

class Car(Vehicle):
    def car_info(self):
        print("This is a car")


class ElectricCar(Car):
    def electric_info(self):
        print("This is an electric car")


#creating object
e1 = ElectricCar()


#calling methods
e1.Vehicle_info()
e1.car_info()
e1.electric_info()


#BASE CLASS
class Father:
    def father_info(self):
        print("Father's name is Rajesh")

#derived class 1
class Mother(Father):
    def mother_info(self):
        print("Mother's name is priya")

#derived class 2
class Son(Mother):
    def son_info(self):
        print("Son's name is john")



#Creating object
s1  = Son()

#calling methods
s1.father_info()
s1.mother_info()
s1.son_info()