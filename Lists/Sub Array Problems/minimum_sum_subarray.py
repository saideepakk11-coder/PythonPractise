numbers = list(map(int, input("Enter numbers: ").split()))

smallestArray = []
minSum = float('inf')

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if sum(subArray) < minSum:
            minSum = sum(subArray)
            smallestArray = subArray
            
print("Minimum Sum Subarray: ",smallestArray)
print("Minimum Sum: ",minSum)