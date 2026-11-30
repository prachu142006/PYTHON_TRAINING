#simple person class
import math
class person:
  dept = "comp"
  def __init__(self,name,age):
       self.name = name
       self.age = age

  def getAge(self):
       return self.age

p1 = person("Prachiti",20)
p_name = p1.name

print("name = ",p_name)


p1_age = p1.getAge()
print("age =" ,p1_age)
p1_dept = p1.dept
print("Dept =",p1_dept)



# Create a class name circle 
#calculate area by using function and take input from user

class Circle:
     def __init__(self,radius):
          self.radius = radius

     def cal_area(self):
         area = 3.14*(self.radius)*(self.radius)
         return area
     
     def cal_perimeter(self):
         perimeter = 2 * math.pi * self.radius
         return perimeter
r = int(input("Enter radius:"))
c1 = Circle(r)
print("radius =",c1.radius)
print("area =",c1.cal_area())

print("perimeter of circle = ",round(c1.cal_perimeter(),2))

# create a class - Course_info 
# collegeName ="Saraswati"
# showInfo()

# class Course_info:
#     college_name = "Saraswati"
    
#     def showInfo(self,course_name,duration):
#         print(f"My course is {course_name} of duration {duration} at {self.college_name}")


# course = Course_info()
# course.showInfo("IT","4")



class Course:
    clg = "Saraswati"

    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration  = duration

def course_details(self):
    return f"My course id {self.course_name} in {self.clg} of duration {self.duration} years"
#creating an object
my_course = Course("IT", 4)
my_course2 = Course("BE" , 5)

#access attributes and methods
print(my_course.course_name)
print(my_course.duration)

print(my_course.course_details())
print(my_course2.course_details())