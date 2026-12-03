list1 = list(map(int, input("enter numbers: ").split()))
list2 = list(map(int, input("enter numbers: ").split()))

combined = list1 + list2 
unique = []

for i in range(len(combined)):
    if combined.count(combined[i]) == 1:
        unique.append(combined[i])
        
print(unique)