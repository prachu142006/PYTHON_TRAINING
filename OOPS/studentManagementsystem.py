#Encapsulation code for Student Management System
#student info
class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def display_info(self):
        print("Name:", self.name)
        print("Roll Number:", self.rollno)
        print("Marks:", self.marks)
        print("-------------------------")
#format
class StudentManagmentSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, rollno, name, marks):
        student = Student(name, rollno, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        for student in self.studentsList:
            student.display_info()

    def find_student(self, rollno):
        for student in self.studentsList:
            if student.rollno == rollno:
                return student
        return None
    
#main function to run the student management system
def main():
    system = StudentManagmentSystem()
    system.add_student(1, "john", 84)
    system.add_student(2, "sam", 45)
    student=system.find_student(1)
    student.display_info()
    #system.display_students()

if __name__ == "__main__":
    main()