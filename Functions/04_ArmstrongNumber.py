def armStrong(num):
    if num < 0:
        print("Please enter positive numbers!")
    else:
        original = num
        length = len(str(num))
        total = 0
        
        while num > 0:
            numm = num % 10
            armstrong = numm ** length
            total += armstrong
            num //= 10
        print(total)
        
        if original == total:
            print(f"{original} is a ArmStrong number")
        else:
            print(f"{original} is not a ArmStrong number")

num = int(input("Enter a number: "))

armStrong(num)            