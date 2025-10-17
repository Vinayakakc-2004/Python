class Bank:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("amount added:",amount,", remanining balance:",self.balance)
    def withdraw(self,amount):
        if (self.balance>=amount):
            self.balance=self.balance-amount
            print("amount withdrawn:",amount,", remaning balance:",self.balance)
        else:
            print("cant withdraw insufficient baalnce")
    def balance_left(self):
        print("balance is:",self.balance)
        return self.balance
acc1=Bank("A101",300)
acc1.deposit(100)
acc1.withdraw(200)
acc1.deposit(800)
acc1.balance_left()
acc2=Bank("A102",900)
acc2.deposit(200)
acc2.balance_left()
print(acc1.balance_left()+acc2.balance_left())

