numbers = list(map(int, input("Enter numbers: ").split()))

largest = float('-inf')
secondLargest = float('-inf')
thirdLargest = float('-inf')

for i in numbers:
    if i > largest:
        thirdLargest = secondLargest
        secondLargest = largest
        largest = i
    elif i > secondLargest and i < largest:
        thirdLargest = secondLargest
        secondLargest = i
    elif i > thirdLargest and i < secondLargest:
        thirdLargest = i

print(largest)
print(secondLargest)
print(thirdLargest)
