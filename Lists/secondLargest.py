# numbers = list(map(int, input("Enter numbers: ").split()))

# largest = float('-inf')
# secondLargest = float('-inf')

# for i in numbers:
#     if i > largest:
#         secondLargest = largest
#         largest = i
#     elif i > secondLargest and i != largest:
#         secondLargest = i

# if secondLargest == float('-inf'):
#     print("Second largest number doesnt Exists!")
# else:
#     print("Second largest Number: ", secondLargest)
    
# To Find the Second largest number
numbers = list(map(int, input("Enter numbers: ").split()))

smallest = float('inf')
secondSmallest = float('inf')

for i in numbers:
    if i < smallest:
        secondSmallest = smallest
        smallest = i
    elif i < secondSmallest and i != smallest:
        secondSmallest = i

if secondSmallest == float('inf'):
    print("Second smallest number doesnt Exists!")
else:
    print("Second Smallest Number: ", secondSmallest)