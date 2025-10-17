class Demo():
    def __init__(wow):
        wow.a=10
        wow.b=20
    def disp(self):
        x=1000
        y=2000
        z=x+y
        return z
d1=Demo()
print(d1.a)
print(d1.b)
r1=d1.disp()  #r1 variable is used to store the return value , so that it wont get deleted
print(r1)