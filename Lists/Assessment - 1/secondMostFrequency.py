numbers = list(map(int, input("Enter numbers: ").split()))

largest = 0
unique = 0
secondMost = 0
secondElement = 0

for i in range(len(numbers)):
    count = numbers.count(numbers[i])
    
    if numbers[i] not in numbers[:i]:
        
        if count > largest:
            
            secondElement = largest
            secondMost =  unique
            
            largest = count
            unique = numbers[i]
            
        elif count > secondMost:
            secondMost = count
            secondElement = numbers[i]

print("Second Most Frequency: ",secondMost)
print("Second Most Element: ",secondElement)