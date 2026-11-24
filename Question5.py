class Bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amount):

        if amount>0:
            self.balance += amount
            print(f"{amount} is deposit")
            print(f"Total balance = {self.balance}")
        else:
            raise ValueError("amount should be positive...")

    def withdraw(self,amount):
        if amount>self.balance:
            print("Insufficient balance!")

        elif amount<=0:
            print("invalid amount?")

        else:
            self.balance -=amount
            print(f"{amount} is withdraw")
            print(f"Total balance = {self.balance}")

class SavingAccount(Bankaccount):
    minimum_balance=500
    def __init__(self, name, balance):
        super().__init__(name, balance)

    def withdraw(self,amount):
        if amount<=0:
            print("amount must be positive:")

        if self.balance-amount>=self.minimum_balance:
            super().withdraw(amount)

        else:
            print("Minimum balance must be maintained:")


a1=SavingAccount("Abhinav Solanki",10000)

a1.withdraw(9000)