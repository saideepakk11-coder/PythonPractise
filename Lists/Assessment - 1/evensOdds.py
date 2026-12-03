numbers = list(map(int, input("Enter numbers: ").split()))

positiveCount = sum(1 for i in numbers if i > 0)
negativeCount = sum(1 for i in numbers if i < 0)
zeros = sum(1 for i in numbers if i == 0)

print(f"Evens: {positiveCount} , Odds: {negativeCount} , zeros: {zeros}")
