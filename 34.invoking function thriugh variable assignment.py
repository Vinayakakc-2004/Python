def fun1():
    print("invoking fun1")
def fun2(a,b):
    c=a+b
    print("the sum is ",c)
fun1()
fun2(15,25)
ptr1=fun1
ptr2=fun2
ptr1()
ptr2(10,2)
print(fun1)
print(ptr1)
print(fun2)
print(ptr2)