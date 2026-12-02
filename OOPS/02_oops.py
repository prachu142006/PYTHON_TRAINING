class Calculator:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Cannot divide by zero"


# Taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Creating object
c1 = Calculator(num1, num2)

# Display results
print("Addition:", c1.add())
print("Subtraction:", c1.subtract())
print("Multiplication:", c1.multiply())
print("Division:", c1.divide())




