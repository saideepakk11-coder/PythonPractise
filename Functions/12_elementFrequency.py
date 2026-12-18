def elementFrequency(numbers):
    checked = []
    
    for i in numbers:
        if i not in checked:
            print(i, ":", numbers.count(i))
            checked.append(i)     
    return ""
            
numbers = list(map(int, input("Enter a list: ").split()))

result = elementFrequency(numbers)
print(result)