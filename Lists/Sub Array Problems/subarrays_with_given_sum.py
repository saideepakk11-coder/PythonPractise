numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter numbers: "))

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArrays = numbers[i:j+1]
        
        if sum(subArrays) == target:
            print(subArrays)