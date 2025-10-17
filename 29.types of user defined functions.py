def func1():                  #no parameter accept and no return value
    a=10
    b=20
    c=a+b
    print("sum is ",c)

def func2():                  #no parameter accept and has return value
    a=20
    b=40
    c=a+b
    return c

def func3(x,y):                  #accept parameter and no return value
    z=x+y
    print("the sum is",z)

def fun4(x,y):                  #accept parameter and has return value
    z=x+y
    return z

func1()
res1=func2()
print(res1)
func3(50,50)
res2=fun4(60,60)
print(res2)