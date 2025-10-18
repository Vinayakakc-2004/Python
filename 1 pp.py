class Demo:
    def disp(self,x=11,y=22,z=33): #give default arguments
        print(x,y,z)

d1=Demo()
a=10
b=20
c=30
d1.disp(a,b,c)
d1.disp(a,b)
d1.disp()
d1.disp(c)
d1.disp(z=c)