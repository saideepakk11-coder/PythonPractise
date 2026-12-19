try:
    age = int(input("Enter your age: "))
    
    if age < 18:
        raise ValueError("Age must be 18 or above!")
    elif age > 40:
        raise ZeroDivisionError("You cannot be that old !")
except ValueError as e:
    print(e)
except ZeroDivisionError as f:
    print(f)