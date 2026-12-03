list1 = list(map(int, input("Enter numbers: ").split()))
list2 = list(map(int, input("Enter numbers: ").split()))


for i in range(len(list1)):
    for j in range(len(list2) ):
        if list1[i] == list2[j]:
            print(list1[i])