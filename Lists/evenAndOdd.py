numbers = list(map(int, input("Enter numbers: ").split()))

evens = []
odds = []

for i in numbers:
    if i % 2 == 0:
        evens.append(i)
    else:
        odds.append(i)
        
print(f"Even numbers: {evens} and Odd numbes: {odds}")