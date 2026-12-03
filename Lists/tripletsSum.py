numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter Target: "))

for i in range(len(numbers)):
    for j in range(i+1, len(numbers)):
        for k in range(j+1, len(numbers)):
            if numbers[i] + numbers[j] + numbers[k] == target:
                print(f"Triplet {i+1}: {numbers[i]} , {numbers[j]} , {numbers[k]}")