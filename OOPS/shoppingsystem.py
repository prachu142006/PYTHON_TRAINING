Products = {
    "Laptop": {
        "brand": "Dell",
        "price": 50000,
        "quantity": 10
    },

    "Mouse": {
        "brand": "Logitech",
        "price": 1500,
        "quantity": 50
    },

    "Keyboard": {
        "brand": "HP",
        "price": 2000,
        "quantity": 30
    }
}


def display_products():

    for name, details in Products.items():
        print("Product:", name)
        print("Brand:", details["brand"])
        print("Price:", details["price"])
        print("Available Quantity:", details["quantity"])
        print("--------------------")


def buy_product():

    product = input("Enter Product Name: ").capitalize()
    quantity = int(input("Enter Quantity: "))

    if product in Products:

        if quantity <= Products[product]["quantity"]:

            price = Products[product]["price"]
            bill = price * quantity

            Products[product]["quantity"] -= quantity

            print("\n----- BILL -----")
            print("Product:", product)
            print("Quantity:", quantity)
            print("Price:", price)
            print("Total Bill:", bill)

        else:
            print("Insufficient Quantity!")

    else:
        print("Product Not Available!")


while True:

    print("\n1. Display Products")
    print("2. Buy Product")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        display_products()

    elif choice == "2":
        buy_product()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")