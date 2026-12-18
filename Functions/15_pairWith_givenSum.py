def findPair(numbers, summ):
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] + numbers[j] == summ:
                print(f"{numbers[i]} + {numbers[j]} = {summ}")

numbers = list(map(int, input("Enter a list of numbers: ").split()))
summ = int(input("Enter sum to find its pairs: "))

result = findPair(numbers, summ)
