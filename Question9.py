# ## Topic Encaptulatin??


# ## Question `1`


# class Bankaccount:
#     def __init__(self,account_holder,_account_number,__balance):
#         self.account_holder=account_holder
#         self._account_number=_account_number
#         self.__balance=__balance

#     def display(self):
#         print("=="*15)
#         print(f"Account_holder:{self.account_holder}")
#         print(f"Account_number:{self._account_number}")
#         print(f"balance:{self.__balance}")

#     @property
#     def balance(self):
#         return self.__balance

#     @balance.setter
#     def balance(self,balance):
#         if balance<0:
#             print("balance cannot be negative:")

#         else:
#             self.__balance

#     def deposit(self,amount):
#         if amount>0:
#             self.__balance+=amount
#             print(f"Total_balance:{self.__balance}")

#         else:
#             raise Exception("amount should be positive:")


#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance-=amount
#             print(f"Total_balance:{self.__balance}")

#         elif amount>self.__balance:
#             print("Insufficient balance")

#         else:
#             print("invaild Amount")


# acc =Bankaccount("Rahul", 123456, 5000)

# acc.display()

# acc.deposit(2000)
# acc.withdraw(1000)

# print(acc.balance)



        

##  Question 2"



class Vehicle:
    def __init__(self,brand,_mode1,__speed):
        self.brand=brand
        self._mode1=_mode1
        self.__speed=__speed

    # def display(self):
        # print("=="*15)
        # print(f"Brand:{self.brand}")
        # print(f"Mode1:{self._mode1}")
        # print(f"Speed:{self.__speed}")

    @property
    def speed(self):
        return self.__speed

    @speed.setter
    def speed(self,speed):
        if speed<0:
            print("Speed cannot be Negative:")

        else:
            self.__speed

    def accelerate(self,amount):
        if amount>0:
            self.speed+=amount
        else:
            print("acceleration cannot be Negative:")


    def brake(self,amount):
        if amount<0:
            print("brake amount cannot be Negative:")
        elif amount > self.speed:
             print("Brake amount cannot exceed current speed")

        else:
            self.speed -= amount
            

class car(Vehicle):
    def __init__(self, brand, _mode1, __speed,fuel_type):
        super().__init__(brand, _mode1, __speed)
        self.fuel_type=fuel_type


    def display_car_details(self):
        print("=="*15)
        print(f"Brand:{self.brand}")
        print(f"Mode1:{self._mode1}")
        print(f"Speed:{self.speed}")
        print(f"fuel_type:{self.fuel_type}")


car = car("Toyota", "Fortuner", 50, "Diesel")

car.accelerate(30)
car.brake(20)

car.display_car_details()

