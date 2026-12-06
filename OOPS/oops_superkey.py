#use of super keyword
class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        #calling the superclass method using super() function
        #super() ka use parent class ke methods ko child class ke andar call karne ke liye hota hai.
        c_name = super().get_company_name()
        print("john works at",c_name)

#creating object of child class
emp =Employee()
emp.info()
emp.get_company_name()
print(emp.get_company_name())