a=999
def fun1():
    global a          #global keyword is used
    a=888
    b=777
    
    print(a)
    print(b)
def fun2():
    global a
    a=666
    b=555
    print(a)
    print(b)
print(a)
fun1()
fun2()
print(a)
fun1()
print(a)