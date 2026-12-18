def rotateList(numbers, k):
    if len(numbers) == 0:
        return "Please enter few elements in the  list  !"
    elif (k > len(numbers)):
        k %= len(numbers)
    
    return numbers[-k:] + numbers[:-k]


numbers = list(map(int, input("Enter numbers in a list: ").split()))
k = int(input("Enter how many  values you rotated: "))

print("After rotating: ", rotateList(numbers, k))
        
        
        