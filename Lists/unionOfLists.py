list1 = list(map(int, input("Enter First list elements: ").split()))
list2 = list(map(int, input("Enter Second list elements: ").split()))

unique = []

for i in range(len(list1)):
    if list1[i] not in unique:
        unique.append(list1[i])
for j in range(len(list2)):
    if list2[j] not in unique:
        unique.append(list2[j])
            
print("List After Union: ",unique)