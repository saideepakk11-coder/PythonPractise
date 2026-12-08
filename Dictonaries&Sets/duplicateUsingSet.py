numbers = [10, 20, 30, 20, 40, 50, 10, 60]

seen = set()
duplicate = set()

for i in numbers:
    if i in seen:
        duplicate.add(i)
    else:
        seen.add(i)

print("Duplicate Numbers: ",duplicate)