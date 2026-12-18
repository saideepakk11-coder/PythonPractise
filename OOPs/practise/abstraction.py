from abc import ABC, abstractmethod

class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        print("Withdraw success")

class SBI(ATM):
    def withdraw(self):
        print("Withdrawn from SBI")
class HDFC (SBI):
   pass

obj = HDFC()
obj.withdraw()