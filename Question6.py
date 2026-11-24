class students:
    school="Lucky Tech Academy::"
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total()/len(self.marks)

    def grade(self):
        avg=self.average()
        if avg>=90:
            return "A"
        elif avg>=70:
            return "B"
        else:
            return "c"

    def report(self):
        return f"{self.name} ({self.roll_no}) avg={self.average():.1f} {self.grade}"



s1=students("abhinav",25,[67,93,54])
s2=students("aarya",26,[23,58,90])

print(s1.report())
print(s2.report())
print(s1.school, "and" ,s2.school)