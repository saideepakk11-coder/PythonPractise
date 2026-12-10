def remove_duplicate(list2):
    # Method - 1 (using set())
    # return sorted(set(list2))
    
    # Method - 2
    original = []
    for i in range(len(list2+1)) and i not in original:
        if  < 2:
            original.append(i)
    return original
            

list2 = list(map(int, input("Enter a list: ").split()))

print("After Removing duplicates: ", remove_duplicate(list2))