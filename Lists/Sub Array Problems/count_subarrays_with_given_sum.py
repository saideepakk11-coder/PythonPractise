numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

count = 0

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if sum(subArray) == target:
            count += 1
            
print("Number of Subarrays: ",count)