class InsufficientBalance(Exception):
    pass

class InvalidAmount(Exception):
    pass

balance = 10000

try:
    amount = int("5000")
    
    if amount <= 0:
        raise InvalidAmount("Withdrawal amount must be greater than zero !")
    
    if amount > balance:
        raise InsufficientBalance("Insufficient Balance !")
    
    balance -= amount
    print("Remaingin balance: ", balance)

except ValueError:
    print("Please Enter valid number !")
    
except InvalidAmount as e:
    print(e)

except InsufficientBalance as e:
    print(e)

    
else:
    print("Withdraw Successfull ")
finally:
    print("Thank you for using our ATM!")  

