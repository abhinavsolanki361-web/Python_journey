
# ATM class banao. Attributes: account_no, pin, balance.
# - check_pin(pin) entered PIN verify kare.
# - withdraw(amount) paise nikale, lekin balance se zyada nahi.

class ATM:
    def __init__(self,account_no,pin,balance):
        self.account=account_no
        self.pin=pin
        self.balance=balance

    def check_pin(self,enter_pin):
        if self.pin == enter_pin:
            print("Pin is verify!")
        else:
            raise ValueError("invailed pin entered...")

    def withdraw(self,amount):

        if amount<=0:
             print("Invalid amount")

        elif amount > self.balance:
            print("Insufficient balance")

        else:
            self.balance -= amount
            print(f"{amount} is withdraw")
            print(f"Total balance = {self.balance}")

    def deposit(self,amount):

        if amount>0:
            self.balance += amount
            print(f"{amount} is deposit")
            print(f"Total balance = {self.balance}")
        else:
            raise ValueError("amount should be positive...")



a1=ATM(312336,123033,10000)

a1.check_pin(123033)
a1.withdraw(1000)
a1.deposit(300)
