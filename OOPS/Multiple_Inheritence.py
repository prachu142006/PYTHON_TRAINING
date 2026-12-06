class person:
    def person_info(self,name,age):
        print("inside person class")
        print("Name:" ,name, "age: ",age)


#parent class 2
class Company:
    def company_info(self,company_name,location):
        print("Inside company class")
        print("Name:",company_name, "Location:",location)

#child class
class Employee(person,Company):
    def Employee_info(self,salary,skill):
        print("Inside employee class")
        print("salary:" , salary,"skill:",skill)

#create object of employee
emp = Employee()

#calling methods of parent classes
emp.person_info("john",25)
emp.company_info("Google","india")
emp.Employee_info("50000","python")