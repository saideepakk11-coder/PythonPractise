def zerosToEnd(numbers):
    nums = []
    zeroes = []
    
    for i in numbers:
        if i == 0:
            zeroes.append(i)
        else:
            nums.append(i)
            
    return nums + zeroes
        

numbers = list(map(int, input("Enter a list of numbers: ").split()))

result = zerosToEnd(numbers)

print("After converstion: ", result)