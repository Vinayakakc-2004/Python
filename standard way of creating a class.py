class Rectangle:
    def __init__(self,length,height):
        self.length=length
        self.height=height
        area = self.length * self.height
        print("area of rectangle",area)
r1=Rectangle(2,3)
r2=Rectangle(9,3)
r3=Rectangle(9,5)
print(r1.length)
