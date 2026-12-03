numbers = list(map(int, input("Enter numbers: ").split()))

first = numbers[0]

for i in range(len(numbers)-1):
    numbers[i] = numbers[i+1]

numbers[-1] = first

print(numbers)

# Using Splicinig --------------
        
# numbers = numbers[1:] + numbers[:1]

# print(numbers)