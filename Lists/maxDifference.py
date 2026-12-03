numbers = list(map(int, input("Enter numbers: ").split()))

maximum = numbers[1] - numbers[0]

for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        difference = numbers[j] - numbers[i]
        
        if difference > maximum:
            maximum = difference
            
print("Maximum Difference: ",maximum)