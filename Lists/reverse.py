numbers = list(map(int, input("Enter numbers: ").split()))

# reversedNum = numbers[::-1]

reversedNum = []
i = len(numbers) - 1

while i >= 0:
    reversedNum.append(numbers[i])
    i -= 1
    
print("Reversed List: ",reversedNum)