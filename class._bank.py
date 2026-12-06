class Bank:
    def __init__(self,ac_no,amt):
        self.ac_no = ac_no #private
        self.bal = bal #private

    def deposit(self,amount):
        self.bal = bal + amount

    def get_balance(self):
        print("Balance =",self.bal)
#input - accountno ,amount
ac_no = 1000
bal = 2000
amount = 3000
b1 = Bank(ac_no,bal)
b1.deposit(amount)
b1.get_balance()