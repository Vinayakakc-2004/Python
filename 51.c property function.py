class Student:
    def __init__(self):
        self.__name1=" "
        self.__name2=" "
    def getter1(self):
        return self.__name
    def setter1(self,value):
        self.__name=value
    setget=property(getter1,setter1)
    def getter2(self):
        return self.__phone
    def setter2(self,value):
        self.__phone=value
    getset = property(getter1, setter1)
S1=Student()
S1.setget="Rama"
print(S1.setget)