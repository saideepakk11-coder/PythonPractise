def fibonacci(num):
    if num <=0:
        print("Please enter number > 0  !")
    elif num == 1:
        print("0")
    else:
        first = 0
        second = 1
        print(first)
        print(second)        
        for i in range(num-2, 0 , -1):
            next_num = first + second
            first = second 
            second = next_num
            print(next_num)
            
            
num = int(input("Enter a number: "))

fibonacci(num)
        