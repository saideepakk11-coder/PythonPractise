class InsufficientBalance(Exception):
    pass

balance = 2000


try:
    
    withdraw = int(input("Enter amount: "))
    
    if withdraw > balance:
        raise InsufficientBalance("You jaffaaa !! Dabbulu lekunda ela raa vasthayy !!!!")

    balance -= withdraw
    print("Remaining Balance: ",balance)
except InsufficientBalance as e:
    print(e)
    
else:
    print("Withdrawal successfull !")

finally:
    print("Transaction Completed !")