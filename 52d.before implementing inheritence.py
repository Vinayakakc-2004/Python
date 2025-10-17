class Cargo():
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryc(self):
        print("plane is carry cargo")
class Passenger():
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryp(self):
        print("plane is carry passenger")
class Fighter():
    def takeoff(self):
        print("plane is takeoff")
    def fly(self):
        print("plane is flying")
    def land(self):
        print("plane is landing")
    def carryw(self):
        print("plane is carry weapons")
c=Cargo()
p=Passenger()
f=Fighter()
c.takeoff()
c.fly()
c.land()
c.carryc()
p.takeoff()
p.fly()
p.land()
p.carryp()
f.takeoff()
f.fly()
f.land()
f.carryw()