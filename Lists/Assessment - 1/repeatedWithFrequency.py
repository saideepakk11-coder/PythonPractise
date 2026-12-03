numbers = list(map(int, input("Enter numbers: ").split()))

unique = []

for i in range(len(numbers)):
    if numbers.count(numbers[i]) > 1 and  numbers[i] not in unique:
        unique.append(numbers[i])
        print(f"{numbers[i]} : {numbers.count(numbers[i])}")
    