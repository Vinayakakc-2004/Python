class Farmer:
    r=2.5
    def __init__(self,p1,t1):
        self.p1=p1
        self.t1=t1
    def calculation(self):
        interest=(self.p1*self.t1*Farmer.r)/100
        print(interest)
f1=Farmer(200000,3)
f1.calculation()