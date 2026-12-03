list1 = list(map(int, input("Enter list 1 numbers: ").split()))
list2 = list(map(int, input("Enter list 2 numbers: ").split()))

list1.extend(list2)

print(list1)