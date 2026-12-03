numbers = list(map(int, input("Enter numbers: ").split()))

minimum = abs(numbers[1] - numbers[0])

for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        difference = numbers[j] - numbers[i]
        
        if difference < minimum:
            minimum = difference
            
print("Minimum Difference: ",minimum)