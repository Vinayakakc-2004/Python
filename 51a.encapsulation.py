class Book:
    def __init__(self):
        self.__pages=100
    def setter(self,value):
        if (value>0):
            self.__pages=value
    def getter(self):
        return self.__pages
b1=Book
b1.setter(b1,99)
res=b1.getter(b1)
print(res)