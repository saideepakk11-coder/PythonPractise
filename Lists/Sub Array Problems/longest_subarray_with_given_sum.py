numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

longestArray = []

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if sum(subArray) == target and  len(subArray) > len(longestArray):
            longestArray = subArray
            
print("Longest Subarray: ",longestArray)
print("Length: ",len(longestArray))