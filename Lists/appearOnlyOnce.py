numbers = list(map(int, input("Enter numbers: ").split()))

unique = []

for i in range(len(numbers)):
    if numbers.count(numbers[i]) == 1:
        unique.append(numbers[i])
        
print("The numbers that appear only Once: ",unique)