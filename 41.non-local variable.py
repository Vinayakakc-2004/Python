def fun1():
    a=10                          #nonlocal variable
    print("from fun1 a",a)
    def fun2():
        b=20                      #local variable
        print("from fun2 b", b)
        print("from fun2 a", a)
    fun2()
    print("from fun1 a", a)
fun1()
