#Functions
num1 = 10
num2 = 20

def addition(num1,num2):
   sum = num1+num2
   print("sum",sum)


def subtraction(num1,num2):
   sub = num1 - num2
   print("subtraction:",sub)

def multiply(num1,num2):
   mul = num1*num2
   print("Multiplication:",mul)

def division(num1,num2):
   div=num1/num2
   print("Division:",div)

addition(num1,num2)
subtraction(num1,num2)
multiply(num1,num2)
division(num1,num2)

#different way
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print(" BASIC CALCULATOR ")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if choice == 1:
    print("Result:", add(a, b))

elif choice == 2:
    print("Result:", subtract(a, b))

elif choice == 3:
    print("Result:", multiply(a, b))

elif choice == 4:
    if b != 0:
        print("Result:", divide(a, b))
    else:
        print("Error! Cannot divide by zero.")

else:
    print("Invalid choice!")


#radius of circle
def circle(radius,pi=3.14):
   area = pi *radius*radius
   print("Aera of circle:",area)
circle(3)

#default arguments in simple intrest 
principal_Amt = float(input("Enter the principal amount:"))
time = float(input("Enter the time in years:"))
def simple_Interest(principal_Amt,time,rate=4):
   SI = (principal_Amt*rate*time)/100
   print("simple interest is:",SI)

simple_Interest(principal_Amt,time)