def missingElement(numbers):
    total = sum(numbers)
    actual = 0    
    for i in range(len(numbers) + 2):
        actual += i

    return actual - total

numbers = list(map(int, input("Enter a list of numbers: ").split()))

result = missingElement(numbers)

print("Missing Element : ",result)