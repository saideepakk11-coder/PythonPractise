numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

smallestArray = []
n = len(numbers) + 1

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if len(subArray) < n and sum(subArray) == target:
            n = len(subArray)
            smallestArray = subArray
            
print("Smallest Subarray: ",smallestArray)
print("Length: ",n)