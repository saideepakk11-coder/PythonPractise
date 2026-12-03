list1 = list(map(int, input("Enter List 1 elements: ").split()))
list2 = list(map(int, input("Enter List 2 elements: ").split()))

unique = []


for i in list1:
    found = False
    
    for j in list2:
        if i == j :
            found = True
    if not found and i not in unique:
        unique.append(i)
print("Unique Elements are: ",unique)