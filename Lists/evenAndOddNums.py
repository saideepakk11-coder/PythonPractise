numbers = list(map(int, input("Enter numbers: ").split()))

evenCount = 0
oddCount = 0

for i in numbers:
    if i % 2 == 0:
        evenCount +=1
    else:
        oddCount +=1
        
print(f"Even numbers: {evenCount} and Odd numbers: {oddCount}")