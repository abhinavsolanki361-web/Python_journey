# class Bank:
#     def __init__(self, name):
#         self.__name = name
#     @property
#     def get_name(self):
#         return self.__name
#     @get_name.setter
#     def set_name(self,name):
#         if len(name)<=3:
#             raise Exception("invalid name:")
#         else:
#             self.__name=name


# b1=Bank("abhinav")
# #getter
# print(b1.get_name)
# #setter
# b1.set_name="aarya"
# #update value
# print(b1.get_name)


####  example of bank ??


class bank:
    def __init__(self,balance):
        self.__balance=balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self,amount):
        if amount < 0:
            raise Exception("Amount can not be Negative:")

        else:
            self.__balance=amount


b1=bank(1000)

print(b1.balance)

b1.balance=100

print(b1.balance)

# b1.balance=-10
# print(b1.balance)