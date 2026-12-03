numbers = list(map(int, input("Enter numbers: ").split()))


for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if sum(subArray) == 0:
            print(subArray)