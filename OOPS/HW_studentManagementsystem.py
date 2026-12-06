# Student Information
class Student:
    def __init__(self,name,rollno,marks):
        self.name= name
        self.rollno =rollno
        self.marks =marks

    def display_info(self):
        print("Name:",self.name)
        print("Roll number:",self.rollno)
        print("Marks:",self.marks)
        print("*********************************")

# Student Management System
class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    #add student
    def add_student(self,rollno,name,marks):
        student = Student(name,rollno,marks)
        self.studentsList.append(student)
        print("student added successful")


    #find student
    def find_student(self,rollno):
        for student in self.studentsList:
            if student.rollno == rollno:
                return student
        return None

    #delete student
    def delete_student(self,rollno):
        for student in self.studentsList:
            if student.rollno == rollno:
                self.studentsList.remove(student)
                print("studnet deleted successfully!")
                return

            print("student not found")

    def display_all_students(self):
            if len(self.studentsList) == 0:
                print("No student available")
            else:
                for student in self.studentsList:
                    student.display_info()


    #main function
def main():

        system = StudentManagementSystem()

        while True:
            print("""
            MENU
            1. Add student
            2. Find student
            3. Delete student
            4. Display all students
            4. Exit
            """)


            choice = input("Enter your choice:")

            if choice == "1":
                rollno = int(input("Enter roll number:"))
                name = (input("Enter student name:"))
                marks = int(input("Enter marks:"))

                system.add_student(rollno,name,marks)

            elif choice == "2":
                rollno = int(input("Enter roll number:"))
                student = system.find_student(rollno)

                if student is not None:
                    student.display_info()
                else:
                    print("student not found!")

            elif choice == "3":
                rollno = int(input("Enter roll number:"))
                system.delete_stduent(rollno)

            elif choice == "4":
                        print("Printing all students")
                        system.display_all_students()
            

            elif choice == "5":
                print("Thank you!")
                break

            else:
                print("Invalid choice! please try again.")


if __name__ == "__main__":
    main()