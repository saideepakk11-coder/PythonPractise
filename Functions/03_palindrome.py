def palindrome(num):
    if num < 0:
        print("Please Enter Positive numbers!")
    else:
        original = num
        reversedd = 0
        while num > 0:
            numm = num % 10
            reversedd = reversedd * 10 + numm
            num //= 10
        
        if original == reversedd:
            print(f"{original} is palindrome number")
        else:
            print(f"{original} is not a palindrome number")
        
num = int(input("Enter a number to check whether its palindrome or not: "))

palindrome(num)