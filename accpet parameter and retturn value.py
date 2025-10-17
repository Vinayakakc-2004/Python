class Demo():
    def __init__(wow):
        wow.a=10
        wow.b=20
    def disp(self,x,y):
        z=x+y
        return z
d1=Demo()
print(d1.a)
print(d1.b)
n1=100
n2=2000
r1=d1.disp(n1,n2) #r1 variable is used to store the return value , so that it wont get deleted
print(r1)