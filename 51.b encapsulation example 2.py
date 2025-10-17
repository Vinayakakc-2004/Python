class Person:
    def __init__(self):
        self.__name=" "
        self.phone=" "
    def getter(self):
        return self.__name
    def getter1(self):
        return self.__phone
    def setter(self,value):
        self.__name=value
    def setter1(self,alue):
        self.__phone=alue
p=Person()
p.setter("RAma")
pri=p.getter()
print(pri)
p.setter1("9380")
prit=p.getter1()
print(prit)