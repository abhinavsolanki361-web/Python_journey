##  Single Inheritance: Create a parent class Animal with an eat() method. Create a child class Dog with a bark() method.




# class Animal:
#     def __init__(self):
#         pass

#     def eat(self):
#         print("animal eat grass")

# class Dog(Animal):
#     def __init__(self):
#         pass

#     def bark(self):
#         print("Dog barks")


# d=Dog()
# d.eat()
# d.bark()



##  Multilevel Inheritance: Create three classes: Grandfather, Father, and Son. Each class should have one method. Demonstrate multilevel inheritance.


# class Grandfather:
#     def __init__(self):
#         pass

#     def property(self):
#         print("Grandfather has a house")

# class father(Grandfather):
#     def __init__(self):
#         super().__init__()

#     def business(self):
#         print("Father runs a business")

# class son(father):
#     def __init__(self):
#         super().__init__()

#     def study(self):
#         print("Son is studying")


# s=son()

# s.study()
# s.business()
# s.property()


##  4. Multiple Inheritance: Create two parent classes Father and Mother. Create a child class Child that inherits from both and accesses their methods.


# class Father:
#     def __init__(self):
#         pass

#     def work(self):
#         print("Father is working")

# class Mother:
#     def __init__(self):
#         pass

#     def cook(self):
#         print("Mother is cooking")

# class Son(Father,Mother):
#     def __init__(self):
#         super().__init__()

#     def play(self):
#         print("Son is playing")


# s=Son()
# s.play()
# s.cook()
# s.work()




##  Hierarchical Inheritance: Create a parent class Vehicle with a start() method. Create two child classes Car and Bike with their own methods.



# class Vehicle:
#     def __init__(self):
#         pass

#     def start(self):
#         print("Vehicle is Starting")


# class Car(Vehicle):
#     def __init__(self):
#         super().__init__()

#     def drive(self):
#         print("Car is driving")


# class Bike(Vehicle):
#     def __init__(self):
#         super().__init__()

#     def ride(self):
#         print("Bike is riding")


# b=Bike()
# c=Car()

# b.start()
# b.ride()
# c.drive()



##   hybrid inheritance:


# class Father:
#     def __init__(self):
#         pass

#     def work(self):
#         print("Father is working")

# class Mother:
#     def __init__(self):
#         pass

#     def cook(self):
#         print("Mother is cooking")

# class Son(Father,Mother):
#     def __init__(self):
#         super().__init__()

#     def play(self):
#         print("Son is playing")


# class Grandson(Son):
#     def __init__(self):
#         super().__init__()

#     def study(self):
#         print("Grandson is studying")


# g=Grandson()
# g.study()
# g.cook()
# g.play()
# g.work()



#### Question University Management System::::


class Person:
    def __init__(self,name,age,**kwargs):
        super().__init__(**kwargs)
        self.name=name
        self.age=age

    def show_person(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self, name, age,course,semester,**kwarge):
        super().__init__(name=name,age=age,**kwarge)
        self.course=course
        self.semester=semester

    def show_student(self):
        print("Course:",self.course)
        print("Semester:",self.semester)

class Employee(Person):
    def __init__(self, name, age,employee_id,salary,**kwarge):
        super().__init__(name=name, age=age,**kwarge)
        self.employee_id=employee_id
        self.salary=salary

    def show_employee(self):
        print("Employee_id:",self.employee_id)
        print("Salary:",self.salary)

class TeachingAssistant(Student,Employee):
    def __init__(self, name, age, course, semester,employee_id,salary):
        super().__init__(name=name, age=age, course=course, semester=semester,employee_id=employee_id,salary=salary)

    def show_role(self):
        print("I am both Student and Employee")

class ResearchAssistant(TeachingAssistant):
    def __init__(self, name, age, course, semester, employee_id, salary):
       super().__init__(name, age, course, semester, employee_id, salary)

    def show_research(self):
        print("Working on Research Project")




p=ResearchAssistant("aarya",19,"B.sc CA","3rd",123033,20000)
p.show_person()
p.show_student()
p.show_employee()
p.show_role()
p.show_research()

print(ResearchAssistant.mro())



