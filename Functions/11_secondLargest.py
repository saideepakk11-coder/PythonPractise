def secondLargest(numbers):
    first = float('-inf')
    second = float('-inf')
    
    
    for i in numbers:
        if i > first:
            second = first
            first = i
        elif i > second and i != first:
            second = i

    if second == float('-inf'):
        return "No Second Largest Element"
    else:
        return second

numbers = list(map(int, input("Enter a list of numbers: ").split()))

result = secondLargest(numbers)

print("Second largest Number: ",result)
