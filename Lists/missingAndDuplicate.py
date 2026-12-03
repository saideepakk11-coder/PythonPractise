numbers = list(map(int, input("Enter numbers: ").split()))

n = len(numbers)

duplicate = 0

for i in range(n + 1):
    if numbers.count(i) > 1:
        duplicate = i
        break
expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)

missing = expected_sum - (actual_sum - duplicate)

print("Missing Element: ",missing)
print("Duplcate Element: ",duplicate)