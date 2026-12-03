numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

longestArray = []

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        subArray = numbers[i:j+1]
        
        if len(subArray) > len(longestArray) and sum(subArray) <= target:
            longestArray = subArray
            
print("Longest Subarray: ",longestArray)
print("Length: ", len(longestArray))