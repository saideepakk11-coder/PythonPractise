numbers = list(map(int, input("Enter numbers: ").split()))

maxSubArray = []
maxSum = float('-inf')

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if sum(subArray) > maxSum:
            maxSum = sum(subArray)
            maxSubArray = subArray

print("Maximum Sum Subarray: ",maxSubArray)
print("Maximum Sum: ",maxSum)