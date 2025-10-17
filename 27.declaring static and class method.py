class Demo:
    x=30
    def __init__(self):
        self.x=20
        self.y=10
    def instancedisp(self):
        print(self.y)
    @staticmethod             #use this for creating staticmethod
    def staticdisp():         #no need to write self
        print(Demo.x)         #access variable using class name  variable
    @classmethod
    def classdisp(cls):       #write cls inside
        print("python")
d1=Demo()
d1.instancedisp()
Demo.staticdisp()             #to call use classname.static methodname
Demo.classdisp()