class A:
    def __init__(self):
        self.a=10
class B(A):
    def __init__(self):
        super().__init__()
        self.b=12
class C(B):
    def __init__(self):
        super().__init__()
        self.c=11
c1=C()
print(c1.b)
print(c1.a)
print(c1.c)