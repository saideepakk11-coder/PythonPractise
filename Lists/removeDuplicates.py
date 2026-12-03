numbers = list(map(int, input("Enter numbers: ").split()))

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)
        
        
print(unique)