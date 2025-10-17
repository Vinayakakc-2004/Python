class Demo:
    def disp(self,x,y):
        x,y=y,x
        return x,y
d1=Demo()
a=10
b=20
print("before")
print(a)
print(b)
print("after")
a,b=d1.disp(a,b)  #remember to store the return
print(a)
print(b)

