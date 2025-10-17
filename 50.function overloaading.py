def fun1():                       #wrong
    print('inside first fun')
def fun1(a):
    print('inside second fun')
def fun1(a,b):
    print('inside third fun')
def fun1(a,b,c):
    print('inside fourth fun')
fun1()

def fun1():                       #correct
    print('inside first fun')
def fun1():
    print('inside second fun')
def fun1():
    print('inside third fun')
def fun1():
    print('inside fourth fun')
fun1()