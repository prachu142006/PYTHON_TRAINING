# class Dog:
#     def __init__(self,name,breed):
#         self.name = name
#         self.breed = breed


#     def display(self):
#         print(f'The dog name is {self.name} and it is of breed {self.breed}')


# dog_1 = Dog("Tommy","Labrador")
# dog_1.display()

# dog_2 = Dog("Rocky","German Shepherd")
# dog_2.display()

# dog_3 = Dog("Bruno","Pug")
# dog_3.display()

# dog_4 = Dog("Max","Golden Retriever")
# dog_4.display()

# dog_5 = Dog("Buddy","Buldog")
# dog_5.display()



class Car:
    def __init__(self,name,brand,color,year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year


    def display(self):
        print("Car name:",self.name)
        print("brand:",self.brand)
        print("color:",self.color)
        print("year:",self.year)

        if(self.year < 2000):
            print(self.name,"should go in scarp")


car1 = Car('Swift',"Maruti Suzuki","White",2018)
car1.display()
car2 = Car('Zen',"Maruti Suzuki","Black",1998)
car2.display()
car3 = Car("Creta", "Hyundai", "Red", 2022)
car3.display()





