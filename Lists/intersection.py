numbers = list(map(int, input("Enter numbers: ").split()))
numbers2 = list(map(int, input("Enter numbers: ").split()))

common = []

for i in range(len(numbers)):
    for j in range(len(numbers2)):
        if numbers[i] == numbers2[j] and numbers[i] not in common:
            common.append(numbers[i])
            
print("Common Numbers are: ",common)