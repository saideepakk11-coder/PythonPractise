numbers = list(map(int, input("Enter numbers: ").split()))

duplicates = []

for i in numbers:
    if numbers.count(i) > 1 and i not in duplicates:
        duplicates.append(i)
        
print("Duplcate numbers are: ",duplicates)