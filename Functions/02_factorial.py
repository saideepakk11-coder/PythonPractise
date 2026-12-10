def factorial(num):
    if num < 0:
        print("Please Enter Positive Numbers !")
    else:
        fact = 1
        for i in range(num, 0, -1):
            fact *= i
        print(f"Factorial of {num} is :{fact}")
    
num = int(input("Enter a number to find its factorial: "))

factorial(num)