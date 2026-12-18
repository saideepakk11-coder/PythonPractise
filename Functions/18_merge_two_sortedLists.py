def mergeTwo(list1, list2):
    return sorted(list1 + list2)

list1 = list(map(int, input("Enter list 1 elements: ").split()))
list2 = list(map(int, input("Enter list 2 elements: ").split()))

print(mergeTwo(list1, list2))