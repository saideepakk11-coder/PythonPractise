numbers = list(map(int, input("Enter numbers: ").split()))

sum = sum(numbers)

# for i in numbers:
#     sum += i
    
average = sum / len(numbers)

print("Average of all the numbers: ",average)
print("Sum of all the numbers: ",sum)
