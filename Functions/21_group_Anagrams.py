def groupAnagram(list1):
    group = []
    visited = []
    
    for i in range(len(list1)):
        if list1[i] in visited:
            continue
        
        
        current_group = [list1[i]]
        visited.append(list1[i])
        
        for j in range(i+1, len(list1)):
            if sorted(list1[i]) == sorted(list1[j]):
                current_group.append(list1[j])
                visited.append(list1[j])
        
        group.append(current_group)
    return group

list1 = list(map(str, input("Enter list elements: ").split()))

print(groupAnagram(list1))