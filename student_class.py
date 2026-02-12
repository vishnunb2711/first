class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def getdata(self):
        self.name=input("enter your name")
        self.age=int(input("enter your age"))
        self.marks=int(input("enter your mark"))

    def is_pass(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"



s1 = Student("",0,0)

s1.getdata()
print("Result:", s1.is_pass())
