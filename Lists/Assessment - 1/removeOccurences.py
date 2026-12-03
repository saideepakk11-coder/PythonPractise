numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter Target: "))

result = []

for i in numbers:
    if i != target:
        result.append(i)
        
print("After Removing Occurences: ",result)