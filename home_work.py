# create a student dictionary to store a student's details:
student_dict = {
    "name" : "Rahul",
    "age" : 20,
    "Branch" : "Computer Engineering"
}

# i) Display the complete dictionary.
print(student_dict)

#ii) Write a program to display the student's age using the key Age.
age = student_dict["age"]
print("stduent's age is",age)


#using get function
age = student_dict.get("age")
print("stdent's by get function is",age)


#Create a dictionary named products with the following data:
product_dict = {
    "Laptop" : 50000,
    "Mouse" : 500,
    "Keyboard" : 1000
}

#i) display the price of Mouse.
mouse_price =  product_dict.get("Mouse")
print("Mouse's price is",mouse_price)

#ii) update price of keyboard to 1200
product_dict["Keyboard"] = 1200

print(product_dict)

#Write a function calculate_grade() that accepts marks and returns:
# A for marks >= 90
#B for marks >= 75
#C for marks >= 50
#F for marks < 50
def calculate_grade(marks):
    if marks >=90:
        return "A"
    elif marks >=75:
        return "B"
    elif marks >=50:
        return "C"
    elif marks < 50:
        return "F"

marks = int(input("Enter your marks:"))
grade = calculate_grade(marks)

print("Your grade is",grade)


#4. Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number(num):
    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10
    return rev

num = int(input("Enter a number:"))
reversed_number = reverse_number(num)
print("Reversed num of",num,"is", reversed_number)


