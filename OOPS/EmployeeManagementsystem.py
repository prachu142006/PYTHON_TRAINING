class Employee:
    def __init__(self, dept_id, name, dep_name, salary):
        self.dept_id = dept_id
        self.name = name
        self.dep_name = dep_name
        self.salary = salary

    def Display_info(self):
        print("Employee id:", self.dept_id)
        print("Employee name:", self.name)
        print("Employee department:", self.dep_name)
        print("Employee salary:", self.salary)
        print("----------------------------------------------")


class EmployeeManagementSystem:
    def __init__(self):
        self.employeesList = []

    def add_employee(self, dept_id, name, dep_name, salary):
        employee = Employee(dept_id, name, dep_name, salary)
        self.employeesList.append(employee)
        print("Employee added successfully")

    def find_employee(self, dept_id):
        for employee in self.employeesList:
            if employee.dept_id == dept_id:
                return employee
        return None

    def delete_employee(self, dept_id):
        for employee in self.employeesList:
            if employee.dept_id == dept_id:
                self.employeesList.remove(employee)
                print("Employee deleted successfully")
                return

        print("Employee not found")

    def display_all_employees(self):
        if len(self.employeesList) == 0:
            print("No employees available")
        else:
            for employee in self.employeesList:
                employee.Display_info()


def main():

    system = EmployeeManagementSystem()

    while True:
        print("""
        Menu
        1. Add employee
        2. Find employee
        3. Delete employee
        4. Display all employees
        5. Exit
        """)

        choice = input("Enter your choice between (1-5):")

        if choice == "1":
            dept_id = int(input("Enter employee department id:"))
            name = input("Enter employee name:")
            dep_name = input("Enter department name:")
            salary = int(input("Enter employee salary:"))

            system.add_employee(dept_id, name, dep_name, salary)

        elif choice == "2":
            dept_id = int(input("Enter department id:"))

            employee = system.find_employee(dept_id)

            if employee is not None:
                employee.Display_info()
            else:
                print("Employee not found!")

        elif choice == "3":
            dept_id = int(input("Enter department id:"))
            system.delete_employee(dept_id)

        elif choice == "4":
            print("Printing all Employees")
            system.display_all_employees()

        elif choice == "5":
            print("THANK YOU!!")
            break

        else:
            print("INVALID CHOICE! Please choose a valid option.")


if __name__ == "__main__":
    main()