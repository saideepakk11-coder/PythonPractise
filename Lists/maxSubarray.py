numbers = list(map(int, input("Enter numbers: ").split()))

maximum = numbers[0]

for i in range(len(numbers)):
    for j in range(i, len(numbers)):
        current_sum = sum(numbers[i:j+1])
        
        if current_sum > maximum:
            maximum = current_sum
            
print("Maximum Subarray value: ",maximum)