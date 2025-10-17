a=10  #its a  global variable stored in global space with address and value in heap, can be accesed anywhere
def fun1():
    print(a)
    b=20            #local variable stored in stack ,+gets deleted camt be accessed anywhere else
    print(b)
def fun2():
    print(a)
    c=30
    print(c)
print(a)
fun1()
fun2()
print(a)
print(c)                #print(c) wont work bcz its gets deleted