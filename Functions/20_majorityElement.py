def majorityElement(numbers):
    majority = None
    for i in numbers:
        if  numbers.count(i) > len(numbers)//2:
            majority = i
    if majority is None:
        return "No Majority Element Found !"
    else:
        return majority

numbers = list(map(int, input("Enter list elements: ").split()))

print("Majority Element: ", majorityElement(numbers))