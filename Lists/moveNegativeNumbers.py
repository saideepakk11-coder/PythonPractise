numbers = list(map(int, input("Enter numbers: ").split()))

negatives = []
positive = []

for i in numbers:
    if i < 0:
        negatives.append(i)
    else:
        positive.append(i)
        
result = negatives + positive

print(result)