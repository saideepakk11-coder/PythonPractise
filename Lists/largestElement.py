# To Find the largest element
# numbers = map(int, input("Enter numbers: ").split())

# largest = 0

# for i in numbers:
#     if i >= largest:
#         largest = i
    
# print("Largest Number: ",largest)

# To Find the Smallest Element
numbers = list(map(int, input("Enter numbers: ").split()))

smallest = numbers[0]

for i in numbers:
    if i <= smallest:
        smallest = i
    
print("Smallest Number: ",smallest)

