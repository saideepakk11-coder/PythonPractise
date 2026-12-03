numbers = list(map(int, input("Enter Sequence of numbers: ").split()))

# sum1 = sum(numbers)
# sum2 = 0

# for i in range(1, len(numbers) + 2):
#     sum2 += i

# if sum1 != sum2:
#     print("Missed value: ",sum2 - sum1)

# Optimized Versions ----

n = len(numbers) + 1

expectedSum = n * (n + 1) // 2
actualSum = sum(numbers)
missing = expectedSum - actualSum

print("Missing number: ",missing)