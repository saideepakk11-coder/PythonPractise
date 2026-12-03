numbers = list(map(int, input("Enter numbers: ").split()))

current = [numbers[0]]
longest = []

for i in range(1, len(numbers)):
    if numbers[i] > numbers[i-1]:
        current.append(numbers[i])
    
    else:
        if len(current) > len(longest):
            longest = current.copy()
        current = [numbers[i]]
        
if len(current) > len(longest):
    longest = current.copy()
    
print("Longest Subarray : ",longest)
print("Length: ",len(longest))