# print("Hello World");

# Find the greater number between two variables
# a=10;
# b=20;
# print("GREATER NUMBER:",max(a,b));

#taking input and checking eligibiltiy to vote
# age = int(input("Enter your age:"));
# if(age>=18):
#     print("you are eligible to vote");
# else:
#     print("you are not eligible to vote");
# Criteria_age = 18;
# if(age>=Criteria_age):
#     print("you are eligible to vote");
# else:
#     print("you are not eligible to vote");

#Balance checking
# min_balance = 2000;
# curr_balance = 8000;
# withdraw_amt = int(input("Enter the amount you want to withdraw:"));
# if(withdraw_amt > curr_balance):
#     print("Insufficient balance");
# elif(curr_balance - withdraw_amt < min_balance):
#     print("insufficient balance,you need to maintain a minimum balance of",min_balance);
# elif(withdraw_amt <= 0):
#     print("Please enter a valid withdrawal amount");
# else:
#     balance = curr_balance - withdraw_amt
#     print("your current balance is:",balance);


#Calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Addition =", num1 + num2)

elif choice == 2:
    print("Subtraction =", num1 - num2)

elif choice == 3:
    print("Multiplication =", num1 * num2)

elif choice == 4:
    if num2 != 0:
        print("Division =", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid choice")
    
