def firstUnique(numbers):
    unique = ""
    for i in range(len(numbers)):
        if numbers.count(numbers[i]) < 2:
            unique = numbers[i]
            break
    
    return unique

list1 = list(map(str, input("Enter a string list: ").split()))

print("First Unique Character: ", firstUnique(list1))