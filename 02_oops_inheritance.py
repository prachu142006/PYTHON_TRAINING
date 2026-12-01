# import math

# class shape:#parent class
#     def calc_area():
#         pass
#     def calc_peri():
#         pass


# class Circle(shape):#child class
#     def __init__(self,r):
#         self.r = r

#     def calc_area(self):
#         return math.pi * self.r * self.r

#     def calc_peri(self):
#         return 2 *math.pi * self.r

# r = 4
# c1 = Circle(r)

# c_peri = round(c1.calc_peri(),2)
# c_area = c1.calc_area()
# print("area of circle is =",c_area)
# print("perimeter of circle is =",c_peri)




class Animal:
    def getName():
        pass
    def noOfLegs():
        pass

class Dog(Animal):
    def __init__(self,name,legs):
        self.name = name
        self.legs = legs

    def getName(self):
        return self.name

    def noOfLegs(self):
        return self.legs


d1 =Dog("Tommy",4)


print("Name of dog is =",d1.getName())
print("No of legs of dog is =",d1.noOfLegs())