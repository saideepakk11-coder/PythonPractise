def max_element(list1):
    maximum = float('-inf')
    for i in list1:
        if i >= maximum:
            maximum = i
            
    return maximum

list1 = list(map(int, input("Enter a list: ").split()))

print("Max element in the list: ", max_element(list1))