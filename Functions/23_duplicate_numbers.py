def duplicates(numbers):
    
    duplicatesNums = []
    
    for i in range(len(numbers)):
        if numbers.count(numbers[i]) > 1 and  numbers[i] not in duplicatesNums:
            duplicatesNums.append(numbers[i])
            
    if duplicates is None:
        return "No Duplicates Found !"
    else:
        return duplicatesNums

list1 = list(map(int, input("Enter list elements: ").split()))

print("Duplacate Elements: ",duplicates(list1))