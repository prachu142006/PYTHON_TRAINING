
#simple banking application
"""isRunning = True
Balance = 8000

while isRunning:
    print("\nMenu")
    print("1. Withdraw")
    print("2. Deposit")
    print("3. Show Balance")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        withdraw = float(input("Enter withdrawal amount: "))

        if withdraw > 0 and withdraw <= Balance:
            Balance = Balance - withdraw
            print("Withdrawal successful")
            print("Remaining balance:", Balance)
        else:
            print("Insufficient balance or invalid amount")

    elif choice == 2:
        deposit = float(input("Enter deposit amount: "))

        if deposit > 0:
            Balance = Balance + deposit
            print("Deposit Successful")
            print("Updated Balance =", Balance)
        else:
            print("Invalid Amount")

    elif choice == 3:
        print("Your Current Balance =", Balance)

    elif choice == 4:
        print("Thank you for using ATM")
        isRunning = False

    else:
        print("Invalid Choice")"""

#using function

Balance = 8000

# Withdraw Function
def withdraw(balance):
    amount = float(input("Enter withdrawal amount: "))

    if amount > 0 and amount <= balance:
        balance = balance - amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance or Invalid Amount")

    return balance


# Deposit Function
def deposit(balance):
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance = balance + amount
        print("Deposit Successful")
        print("Updated Balance:", balance)
    else:
        print("Invalid Amount")

    return balance


# Show Balance Function
def show_balance(balance):
    print("Your Current Balance =", balance)


# Main Function
def atm():
    balance = 8000

    while True:
     
        print("\nMenu")
        print("1. Withdraw")
        print("2. Deposit")
        print("3. Show Balance")
        print("4. Exit")


        try:
            choice = int(input("Enter your choice (1-4): "))

            if choice == 1:
                balance = withdraw(balance)

            elif choice == 2:
                 balance = deposit(balance)

            elif choice == 3:
              show_balance(balance)

            elif choice == 4:
               print("Thank you for using ATM")
               break

            else:
               print("Invalid Choice")
        except ValueError:
            print ("invalid input,please enter a number");

atm()