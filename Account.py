class account:

    def __init__(self,bal,acc_no):
        self.balance=bal
        self.account_no=acc_no

    def debit(self,amount):
        self.balance -= amount
        print("Rs.",amount,"was debited..")
        print("Total balance =",self.get_balance())

    def credit(self,amount):
        self.balance += amount
        print("Rs.",amount,"was credited..")
        print("Total balance =",self.get_balance())

    def get_balance(self):
        return self.balance

acc1=account(10000,123033)
acc1.debit(750)
acc1.credit(1164)
acc1.debit(2367)
acc1.credit(7640)

