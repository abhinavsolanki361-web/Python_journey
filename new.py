# class student:

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# s1=student("Abhinav",23)
# print(s1.name)
# print(s1.age)

# #  ?????????????????????

# class car:

#     def __init__(self,color,price):
#         self.color=color
#         self.price=price

# c1=car("Black",500000)

# print(c1.color)
# print(c1.price)


##  Question 3

# class car:

#     def __init__(self,color,price):
#         self.color=color
#         self.price=price

#     def start(self):
#         print("car is starting...")

#     def show_details(self):
#         print("color:",self.color)
#         print("price:",self.price)

# c1=car("Black",500000)


# c1.start()
# c1.show_details()

### Question 4


class student:
    collage="KA PG kasganj"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def study(self):
        print(self.name,"is studying...")

s1=student("rahul",19)

s2=student("abhi",19)

s1.study()
s2.study()

print(s1.collage)
print(s2.collage)