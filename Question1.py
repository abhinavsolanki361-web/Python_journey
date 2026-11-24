
# Student class banao. Attributes: name, roll_no, marks.
# - display() student ki details print kare.
# - check_result() marks 33 ya usse zyada hone par Pass, warna Fail print kare.

class student:

    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

    # use methods
    
    def display(self):
        print(f"My name is {self.name} or roll_no is {self.roll_no} and My marks {self.marks}....")

    def check_result(self):
        if self.marks>=33:
            print(f"{self.name} is pass...")
        else:
             print(f"{self.name} is fail...")


s1=student("abhinav",28,57)

s2=student("priyanshi",12,23)

s1.display()
s1.check_result()


s2.display()
s2.check_result()