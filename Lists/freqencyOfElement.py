numbers = list(map(int, input("Enter numbers: ").split()))

count = []

for i in range(len(numbers)):
    if numbers.count(numbers[i]) > 0 and numbers[i] not in count:
        count.append(numbers[i])
        print(f" {numbers[i]} : {numbers.count(numbers[i])}")