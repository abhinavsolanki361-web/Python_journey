#  single inheritance:::

# class animal:
#     def __init__(self):
#         pass

#     def eat(self):
#         print("animal is eating..")

# class dog(animal):
#     def __init__(self):
#         pass

#     def bark(self):
#         print("dog is barking..")

# d1=dog()

# d1.eat()
# d1.bark()



##  overriding method???

# class animal:
#     def __init__(self):
#         pass

#     def sound(self):
#         print("animal make sounds:")

# class dog(animal):
#     def __init__(self):
#         pass

#     def sound(self):
#         print("dog barks:")

# d1=dog()

# d1.sound()



## multi-level inheritance  


class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

class manager(Employee):

    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department=department


class Director(manager):

    def __init__(self, name, salary, department,bonus):
        super().__init__(name, salary, department)
        self.bonus=bonus


    def display(self):
        print(f"Name:{self.name}")
        print(f"Salary:{self.salary}")
        print(f"Department:{self.department}")
        print(f"bonus:{self.bonus}")
        print("Total Salary:", self.salary + self.bonus)

s1=Director("Abhinav Solanki",10000,"IT",2000)

s1.display()



        







