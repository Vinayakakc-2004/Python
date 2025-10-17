class Student:
    def  __init__(self):
        self.name="rama"
        self.age = 21
        self.qualification = "be"
        self.mob=9380555941

    def eat(self):
        print("student is eating")

    def study(self):
        print("student is studying")

s1=Student()
print(s1.name)
print(s1.age)
print(s1.qualification)
print(s1.mob)
s1.eat()
s1.study()
