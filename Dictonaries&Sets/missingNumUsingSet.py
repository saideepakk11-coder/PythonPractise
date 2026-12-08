numbers = [1, 2, 4, 6, 7, 10]

num = set(numbers)

missing = []

for i in range(1, numbers[-1] + 1):
    if i not in num:
        missing.append(i)
        
print(missing)