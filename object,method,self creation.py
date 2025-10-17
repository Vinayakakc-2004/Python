class Fan:
    def __init__(self):
        self.brand="bajaj"
        self.color ="red"
        print(self)
f1=Fan()            #when the object is created here, pvm sends its address to self by default
print(f1)
f2=f1               #here f2 is storing address of f1 , bcz its a refrence variable and all variable stores address
print(f2)
f3
