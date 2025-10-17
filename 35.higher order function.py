def fun1():
    print("invoking fun1")
def fun2(a,b):
    c=a+b
    print("the sum is ",c)
def display(ptr1,ptr2):
    ptr1()
    a=10
    b=20
    ptr2(a,b)
fun1()
fun2(15,25)
ptr3=fun1
ptr4=fun2
ptr3()
ptr4(10,2)
display(ptr3,ptr4)