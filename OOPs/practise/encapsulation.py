# Encapsulation

class bank():
    
    def __init__(self):
        self.__balance = 1000
    
    def deposit(self, amount):
        self.__balance += amount
    
    def displayBalance(self):
        print("Total Balance: ", self.__balance)
    
    def withdraw(self, amount):
        self.__balance -= amount
        print("Updated Balance: ", self.__balance)
        
b = bank()

b.deposit(500)
b.__balance = 0
b.displayBalance()
b.withdraw(200)